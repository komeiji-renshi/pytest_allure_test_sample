"""
用户数据模型
"""
from dataclasses import dataclass
from typing import Optional
from datetime import datetime
import hashlib


@dataclass
class User:
    """用户数据类"""
    username: str
    email: str
    password: str
    role: str = "user"
    is_active: bool = True
    created_at: Optional[datetime] = None
    last_login: Optional[datetime] = None
    user_id: Optional[int] = None
    
    def __post_init__(self):
        """初始化后处理"""
        if self.created_at is None:
            self.created_at = datetime.now()
        
        # 对密码进行哈希处理
        self.password = self._hash_password(self.password)
    
    def _hash_password(self, password: str) -> str:
        """密码哈希处理"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def verify_password(self, password: str) -> bool:
        """验证密码"""
        return self.password == self._hash_password(password)
    
    def update_last_login(self):
        """更新最后登录时间"""
        self.last_login = datetime.now()
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "role": self.role,
            "is_active": self.is_active,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "last_login": self.last_login.isoformat() if self.last_login else None
        }
    
    def __str__(self) -> str:
        return f"User(username='{self.username}', email='{self.email}', role='{self.role}')"
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, User):
            return False
        return self.username == other.username and self.email == other.email
