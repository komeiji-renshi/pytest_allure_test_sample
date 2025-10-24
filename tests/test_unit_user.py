"""
单元测试 - 用户模型测试
"""
import pytest
import allure
from datetime import datetime
from src.user import User


@allure.feature("用户模型")
class TestUser:
    """用户模型测试类"""
    
    @allure.story("用户创建")
    @allure.title("测试创建有效用户")
    def test_create_valid_user(self):
        """测试创建有效用户"""
        with allure.step("创建用户对象"):
            user = User(
                username="testuser",
                email="test@example.com",
                password="password123",
                role="user"
            )
        
        with allure.step("验证用户属性"):
            assert user.username == "testuser"
            assert user.email == "test@example.com"
            assert user.role == "user"
            assert user.is_active is True
            assert user.created_at is not None
            assert user.user_id is None
    
    @allure.story("用户创建")
    @allure.title("测试用户密码哈希")
    def test_password_hashing(self):
        """测试用户密码哈希"""
        password = "password123"
        user = User(
            username="testuser",
            email="test@example.com",
            password=password,
            role="user"
        )
        
        with allure.step("验证密码已被哈希"):
            assert user.password != password
            assert len(user.password) == 64  # SHA256哈希长度
    
    @allure.story("用户认证")
    @allure.title("测试密码验证")
    def test_password_verification(self):
        """测试密码验证"""
        user = User(
            username="testuser",
            email="test@example.com",
            password="password123",
            role="user"
        )
        
        with allure.step("验证正确密码"):
            assert user.verify_password("password123") is True
        
        with allure.step("验证错误密码"):
            assert user.verify_password("wrongpassword") is False
    
    @allure.story("用户属性")
    @allure.title("测试用户转换为字典")
    def test_user_to_dict(self):
        """测试用户转换为字典"""
        user = User(
            username="testuser",
            email="test@example.com",
            password="password123",
            role="user"
        )
        
        user_dict = user.to_dict()
        
        with allure.step("验证字典包含所有必要字段"):
            assert "username" in user_dict
            assert "email" in user_dict
            assert "role" in user_dict
            assert "is_active" in user_dict
            assert "created_at" in user_dict
            assert user_dict["username"] == "testuser"
    
    @allure.story("用户属性")
    @allure.title("测试用户字符串表示")
    def test_user_str_representation(self):
        """测试用户字符串表示"""
        user = User(
            username="testuser",
            email="test@example.com",
            password="password123",
            role="user"
        )
        
        user_str = str(user)
        
        with allure.step("验证字符串表示"):
            assert "testuser" in user_str
            assert "test@example.com" in user_str
            assert "user" in user_str
    
    @allure.story("用户属性")
    @allure.title("测试用户相等性比较")
    def test_user_equality(self):
        """测试用户相等性比较"""
        user1 = User(
            username="testuser",
            email="test@example.com",
            password="password123",
            role="user"
        )
        
        user2 = User(
            username="testuser",
            email="test@example.com",
            password="differentpassword",
            role="admin"
        )
        
        user3 = User(
            username="differentuser",
            email="test@example.com",
            password="password123",
            role="user"
        )
        
        with allure.step("验证相同用户名和邮箱的用户相等"):
            assert user1 == user2
        
        with allure.step("验证不同用户名或邮箱的用户不相等"):
            assert user1 != user3
    
    @allure.story("用户登录")
    @allure.title("测试更新最后登录时间")
    def test_update_last_login(self):
        """测试更新最后登录时间"""
        user = User(
            username="testuser",
            email="test@example.com",
            password="password123",
            role="user"
        )
        
        with allure.step("验证初始最后登录时间为None"):
            assert user.last_login is None
        
        with allure.step("更新最后登录时间"):
            user.update_last_login()
            
            assert user.last_login is not None
            assert isinstance(user.last_login, datetime)
    
    @allure.story("用户创建")
    @allure.title("测试用户默认值")
    def test_user_defaults(self):
        """测试用户默认值"""
        user = User(
            username="testuser",
            email="test@example.com",
            password="password123"
        )
        
        with allure.step("验证默认值"):
            assert user.role == "user"
            assert user.is_active is True
            assert user.created_at is not None
            assert user.last_login is None
            assert user.user_id is None
    
    @allure.story("用户创建")
    @allure.title("测试用户自定义属性")
    def test_user_custom_properties(self):
        """测试用户自定义属性"""
        custom_date = datetime(2023, 1, 1)
        user = User(
            username="testuser",
            email="test@example.com",
            password="password123",
            role="admin",
            is_active=False,
            created_at=custom_date,
            user_id=123
        )
        
        with allure.step("验证自定义属性"):
            assert user.role == "admin"
            assert user.is_active is False
            assert user.created_at == custom_date
            assert user.user_id == 123


@allure.feature("用户模型边界测试")
class TestUserBoundary:
    """用户模型边界测试类"""
    
    @allure.story("边界条件")
    @allure.title("测试空字符串用户名")
    def test_empty_username(self):
        """测试空字符串用户名"""
        user = User(
            username="",
            email="test@example.com",
            password="password123"
        )
        
        assert user.username == ""
    
    @allure.story("边界条件")
    @allure.title("测试特殊字符用户名")
    def test_special_characters_username(self):
        """测试特殊字符用户名"""
        user = User(
            username="user@#$%",
            email="test@example.com",
            password="password123"
        )
        
        assert user.username == "user@#$%"
    
    @allure.story("边界条件")
    @allure.title("测试长密码")
    def test_long_password(self):
        """测试长密码"""
        long_password = "a" * 1000
        user = User(
            username="testuser",
            email="test@example.com",
            password=long_password
        )
        
        with allure.step("验证长密码处理"):
            assert user.verify_password(long_password) is True
    
    @allure.story("边界条件")
    @allure.title("测试特殊字符密码")
    def test_special_characters_password(self):
        """测试特殊字符密码"""
        special_password = "!@#$%^&*()_+-=[]{}|;':\",./<>?"
        user = User(
            username="testuser",
            email="test@example.com",
            password=special_password
        )
        
        with allure.step("验证特殊字符密码处理"):
            assert user.verify_password(special_password) is True
