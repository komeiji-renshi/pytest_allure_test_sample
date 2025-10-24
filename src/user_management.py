"""
用户管理系统核心逻辑
"""
from typing import List, Optional, Dict
from datetime import datetime
import json
import os
from .user import User
from .exceptions import UserNotFoundError, UserAlreadyExistsError, InvalidUserDataError
from .logger import get_logger

# 获取日志器
logger = get_logger("user_management")


class UserManager:
    """用户管理器"""
    
    def __init__(self, data_file: str = "users.json"):
        self.data_file = data_file
        self.users: Dict[str, User] = {}
        self.next_user_id = 1
        logger.info(f"初始化用户管理器，数据文件: {data_file}")
        self.load_users()
    
    def load_users(self):
        """从文件加载用户数据"""
        if os.path.exists(self.data_file):
            try:
                logger.debug(f"开始加载用户数据文件: {self.data_file}")
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    user_count = 0
                    for user_data in data.get('users', []):
                        user = self._dict_to_user(user_data)
                        self.users[user.username] = user
                        if user.user_id and user.user_id >= self.next_user_id:
                            self.next_user_id = user.user_id + 1
                        user_count += 1
                logger.info(f"成功加载 {user_count} 个用户数据")
            except (json.JSONDecodeError, KeyError, ValueError) as e:
                logger.error(f"加载用户数据失败: {e}")
                print(f"加载用户数据失败: {e}")
        else:
            logger.info("用户数据文件不存在，将创建新的用户数据")
    
    def save_users(self):
        """保存用户数据到文件"""
        data = {
            "users": [user.to_dict() for user in self.users.values()],
            "next_user_id": self.next_user_id,
            "last_updated": datetime.now().isoformat()
        }
        try:
            logger.debug(f"开始保存用户数据到文件: {self.data_file}")
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            logger.info(f"成功保存 {len(self.users)} 个用户数据")
        except Exception as e:
            logger.error(f"保存用户数据失败: {e}")
            print(f"保存用户数据失败: {e}")
    
    def _dict_to_user(self, user_data: dict) -> User:
        """将字典转换为User对象"""
        user = User(
            username=user_data['username'],
            email=user_data['email'],
            password=user_data.get('password', ''),
            role=user_data.get('role', 'user'),
            is_active=user_data.get('is_active', True)
        )
        user.user_id = user_data.get('user_id')
        if user_data.get('created_at'):
            user.created_at = datetime.fromisoformat(user_data['created_at'])
        if user_data.get('last_login'):
            user.last_login = datetime.fromisoformat(user_data['last_login'])
        return user
    
    def add_user(self, user: User) -> User:
        """添加用户"""
        logger.debug(f"尝试添加用户: {user.username}")
        if not self._validate_user_data(user):
            logger.error(f"用户数据无效: {user.username}")
            raise InvalidUserDataError("用户数据无效")
        
        if user.username in self.users:
            logger.warning(f"用户名已存在: {user.username}")
            raise UserAlreadyExistsError(f"用户名 '{user.username}' 已存在")
        
        user.user_id = self.next_user_id
        self.next_user_id += 1
        self.users[user.username] = user
        logger.info(f"成功添加用户: {user.username} (ID: {user.user_id})")
        self.save_users()
        return user
    
    def get_user(self, username: str) -> User:
        """获取用户"""
        if username not in self.users:
            raise UserNotFoundError(f"用户 '{username}' 不存在")
        return self.users[username]
    
    def get_user_by_id(self, user_id: int) -> User:
        """根据ID获取用户"""
        for user in self.users.values():
            if user.user_id == user_id:
                return user
        raise UserNotFoundError(f"用户ID '{user_id}' 不存在")
    
    def get_all_users(self) -> List[User]:
        """获取所有用户"""
        return list(self.users.values())
    
    def update_user(self, username: str, **kwargs) -> User:
        """更新用户信息"""
        if username not in self.users:
            raise UserNotFoundError(f"用户 '{username}' 不存在")
        
        user = self.users[username]
        
        # 更新允许的字段
        allowed_fields = ['email', 'role', 'is_active']
        for field, value in kwargs.items():
            if field in allowed_fields and hasattr(user, field):
                setattr(user, field, value)
        
        self.save_users()
        return user
    
    def delete_user(self, username: str) -> bool:
        """删除用户"""
        if username not in self.users:
            raise UserNotFoundError(f"用户 '{username}' 不存在")
        
        del self.users[username]
        self.save_users()
        return True
    
    def authenticate_user(self, username: str, password: str) -> Optional[User]:
        """用户认证"""
        try:
            user = self.get_user(username)
            if user.is_active and user.verify_password(password):
                user.update_last_login()
                self.save_users()
                return user
        except UserNotFoundError:
            pass
        return None
    
    def get_users_by_role(self, role: str) -> List[User]:
        """根据角色获取用户"""
        return [user for user in self.users.values() if user.role == role]
    
    def search_users(self, keyword: str) -> List[User]:
        """搜索用户"""
        keyword = keyword.lower()
        results = []
        for user in self.users.values():
            if (keyword in user.username.lower() or 
                keyword in user.email.lower()):
                results.append(user)
        return results
    
    def get_user_count(self) -> int:
        """获取用户总数"""
        return len(self.users)
    
    def get_active_user_count(self) -> int:
        """获取活跃用户数"""
        return len([user for user in self.users.values() if user.is_active])
    
    def clear_all_users(self):
        """清空所有用户（用于测试）"""
        self.users.clear()
        self.next_user_id = 1
        if os.path.exists(self.data_file):
            os.remove(self.data_file)
    
    def _validate_user_data(self, user: User) -> bool:
        """验证用户数据"""
        if not user.username or not user.email:
            return False
        
        if '@' not in user.email:
            return False
        
        if len(user.username) < 3:
            return False
        
        return True
    
    def export_users(self, filename: str = None) -> str:
        """导出用户数据"""
        if filename is None:
            filename = f"users_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        export_data = {
            "export_time": datetime.now().isoformat(),
            "total_users": self.get_user_count(),
            "users": [user.to_dict() for user in self.users.values()]
        }
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, ensure_ascii=False, indent=2)
        
        return filename
    
    def import_users(self, filename: str) -> int:
        """导入用户数据"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            imported_count = 0
            for user_data in data.get('users', []):
                try:
                    user = self._dict_to_user(user_data)
                    if user.username not in self.users:
                        user.user_id = self.next_user_id
                        self.next_user_id += 1
                        self.users[user.username] = user
                        imported_count += 1
                except Exception as e:
                    print(f"导入用户失败: {user_data.get('username', 'unknown')}, 错误: {e}")
            
            self.save_users()
            return imported_count
        except Exception as e:
            raise InvalidUserDataError(f"导入用户数据失败: {e}")
