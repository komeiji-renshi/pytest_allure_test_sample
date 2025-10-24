"""
单元测试 - 用户管理测试
"""
import pytest
import allure
import tempfile
import os
from src.user_management import UserManager
from src.user import User
from src.exceptions import UserNotFoundError, UserAlreadyExistsError, InvalidUserDataError


@allure.feature("用户管理")
class TestUserManager:
    """用户管理器测试类"""
    
    @allure.story("用户添加")
    @allure.title("测试添加有效用户")
    def test_add_valid_user(self, temp_user_manager, sample_user):
        """测试添加有效用户"""
        with allure.step("添加用户"):
            added_user = temp_user_manager.add_user(sample_user)
        
        with allure.step("验证用户添加成功"):
            assert added_user.user_id is not None
            assert added_user.username == sample_user.username
            assert temp_user_manager.get_user_count() == 1
    
    @allure.story("用户添加")
    @allure.title("测试添加重复用户")
    def test_add_duplicate_user(self, temp_user_manager, sample_user):
        """测试添加重复用户"""
        temp_user_manager.add_user(sample_user)
        
        with allure.step("尝试添加重复用户"):
            with pytest.raises(UserAlreadyExistsError):
                temp_user_manager.add_user(sample_user)
    
    @allure.story("用户获取")
    @allure.title("测试获取存在的用户")
    def test_get_existing_user(self, temp_user_manager, sample_user):
        """测试获取存在的用户"""
        temp_user_manager.add_user(sample_user)
        
        with allure.step("获取用户"):
            retrieved_user = temp_user_manager.get_user(sample_user.username)
        
        with allure.step("验证用户信息"):
            assert retrieved_user.username == sample_user.username
            assert retrieved_user.email == sample_user.email
    
    @allure.story("用户获取")
    @allure.title("测试获取不存在的用户")
    def test_get_nonexistent_user(self, temp_user_manager):
        """测试获取不存在的用户"""
        with allure.step("尝试获取不存在的用户"):
            with pytest.raises(UserNotFoundError):
                temp_user_manager.get_user("nonexistent")
    
    @allure.story("用户认证")
    @allure.title("测试用户认证成功")
    def test_authenticate_valid_user(self, temp_user_manager, sample_user):
        """测试用户认证成功"""
        temp_user_manager.add_user(sample_user)
        
        with allure.step("认证用户"):
            authenticated_user = temp_user_manager.authenticate_user(
                sample_user.username, 
                "password123"
            )
        
        with allure.step("验证认证成功"):
            assert authenticated_user is not None
            assert authenticated_user.username == sample_user.username
    
    @allure.story("用户认证")
    @allure.title("测试用户认证失败")
    def test_authenticate_invalid_user(self, temp_user_manager, sample_user):
        """测试用户认证失败"""
        temp_user_manager.add_user(sample_user)
        
        with allure.step("尝试错误密码认证"):
            authenticated_user = temp_user_manager.authenticate_user(
                sample_user.username, 
                "wrongpassword"
            )
        
        with allure.step("验证认证失败"):
            assert authenticated_user is None
    
    @allure.story("用户更新")
    @allure.title("测试更新用户信息")
    def test_update_user(self, temp_user_manager, sample_user):
        """测试更新用户信息"""
        temp_user_manager.add_user(sample_user)
        
        with allure.step("更新用户信息"):
            updated_user = temp_user_manager.update_user(
                sample_user.username,
                email="newemail@example.com",
                role="admin"
            )
        
        with allure.step("验证更新成功"):
            assert updated_user.email == "newemail@example.com"
            assert updated_user.role == "admin"
    
    @allure.story("用户删除")
    @allure.title("测试删除用户")
    def test_delete_user(self, temp_user_manager, sample_user):
        """测试删除用户"""
        temp_user_manager.add_user(sample_user)
        
        with allure.step("删除用户"):
            result = temp_user_manager.delete_user(sample_user.username)
        
        with allure.step("验证删除成功"):
            assert result is True
            assert temp_user_manager.get_user_count() == 0
        
        with allure.step("验证用户已不存在"):
            with pytest.raises(UserNotFoundError):
                temp_user_manager.get_user(sample_user.username)
    
    @allure.story("用户搜索")
    @allure.title("测试搜索用户")
    def test_search_users(self, temp_user_manager):
        """测试搜索用户"""
        # 创建测试用户
        test_user = User("testuser", "test@example.com", "password123", "user")
        temp_user_manager.add_user(test_user)
        
        with allure.step("搜索用户"):
            results = temp_user_manager.search_users("test")
        
        with allure.step("验证搜索结果"):
            assert len(results) == 1
            assert results[0].username == "testuser"
    
    @allure.story("用户统计")
    @allure.title("测试用户统计信息")
    def test_user_statistics(self, temp_user_manager):
        """测试用户统计信息"""
        # 创建测试用户
        for i in range(3):
            user = User(f"statuser{i}", f"stat{i}@example.com", "password123", "user")
            temp_user_manager.add_user(user)
        
        with allure.step("获取用户统计"):
            total_count = temp_user_manager.get_user_count()
            active_count = temp_user_manager.get_active_user_count()
        
        with allure.step("验证统计信息"):
            assert total_count == 3
            assert active_count == 3
    
    @allure.story("用户角色")
    @allure.title("测试按角色获取用户")
    def test_get_users_by_role(self, temp_user_manager):
        """测试按角色获取用户"""
        # 创建不同角色的用户
        user1 = User("roleuser1", "role1@example.com", "password123", "user")
        user2 = User("roleuser2", "role2@example.com", "password123", "admin")
        user3 = User("roleuser3", "role3@example.com", "password123", "user")
        
        temp_user_manager.add_user(user1)
        temp_user_manager.add_user(user2)
        temp_user_manager.add_user(user3)
        
        with allure.step("按角色获取用户"):
            user_role_users = temp_user_manager.get_users_by_role("user")
        
        with allure.step("验证角色过滤"):
            assert len(user_role_users) == 2
            for user in user_role_users:
                assert user.role == "user"
    
    @allure.story("用户导入导出")
    @allure.title("测试用户数据导出")
    def test_export_users(self, temp_user_manager, multiple_users):
        """测试用户数据导出"""
        with allure.step("导出用户数据"):
            filename = temp_user_manager.export_users()
        
        with allure.step("验证导出文件存在"):
            assert os.path.exists(filename)
            
            # 清理导出文件
            os.remove(filename)
    
    @allure.story("用户导入导出")
    @allure.title("测试用户数据导入")
    def test_import_users(self, temp_user_manager):
        """测试用户数据导入"""
        # 创建测试导入数据
        import_data = {
            "users": [
                {
                    "username": "importuser1",
                    "email": "import1@example.com",
                    "password": "password123",
                    "role": "user",
                    "is_active": True
                },
                {
                    "username": "importuser2",
                    "email": "import2@example.com",
                    "password": "password456",
                    "role": "admin",
                    "is_active": True
                }
            ]
        }
        
        # 创建临时导入文件
        import tempfile
        with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
            import json
            json.dump(import_data, f)
            import_filename = f.name
        
        try:
            with allure.step("导入用户数据"):
                imported_count = temp_user_manager.import_users(import_filename)
            
            with allure.step("验证导入成功"):
                assert imported_count == 2
                assert temp_user_manager.get_user_count() == 2
        finally:
            # 清理临时文件
            os.unlink(import_filename)


@allure.feature("用户管理边界测试")
class TestUserManagerBoundary:
    """用户管理器边界测试类"""
    
    @allure.story("边界条件")
    @allure.title("测试无效用户数据")
    def test_add_invalid_user(self, temp_user_manager):
        """测试添加无效用户数据"""
        invalid_user = User(
            username="",  # 空用户名
            email="invalid-email",  # 无效邮箱
            password="",
            role="user"
        )
        
        with allure.step("尝试添加无效用户"):
            with pytest.raises(InvalidUserDataError):
                temp_user_manager.add_user(invalid_user)
    
    @allure.story("边界条件")
    @allure.title("测试空用户管理器")
    def test_empty_user_manager(self, temp_user_manager):
        """测试空用户管理器"""
        with allure.step("验证空管理器状态"):
            assert temp_user_manager.get_user_count() == 0
            assert temp_user_manager.get_active_user_count() == 0
            assert temp_user_manager.get_all_users() == []
    
    @allure.story("边界条件")
    @allure.title("测试大量用户操作")
    def test_large_number_of_users(self, temp_user_manager):
        """测试大量用户操作"""
        users = []
        
        with allure.step("创建大量用户"):
            for i in range(100):
                user = User(
                    username=f"user{i}",
                    email=f"user{i}@example.com",
                    password=f"password{i}",
                    role="user"
                )
                temp_user_manager.add_user(user)
                users.append(user)
        
        with allure.step("验证用户数量"):
            assert temp_user_manager.get_user_count() == 100
        
        with allure.step("测试搜索性能"):
            results = temp_user_manager.search_users("user5")
            # 搜索"user5"会匹配所有包含"user5"的用户名，如user50, user51等
            assert len(results) >= 1
            # 验证至少找到了user5
            assert any(user.username == "user5" for user in results)
        
        with allure.step("清理测试数据"):
            temp_user_manager.clear_all_users()
            assert temp_user_manager.get_user_count() == 0
