"""
测试专用的conftest配置
"""
import pytest
import allure
import tempfile
import os
from src.user_management import UserManager


@pytest.fixture(scope="function")
def temp_user_manager():
    """临时用户管理器fixture"""
    # 创建临时文件
    temp_file = tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False)
    temp_file.close()
    
    # 创建用户管理器
    manager = UserManager(data_file=temp_file.name)
    
    yield manager
    
    # 清理
    manager.clear_all_users()
    if os.path.exists(temp_file.name):
        os.unlink(temp_file.name)


@pytest.fixture
def mock_user_data():
    """模拟用户数据"""
    return {
        "username": "testuser",
        "email": "test@example.com",
        "password": "testpass123",
        "role": "user"
    }


@pytest.fixture
def mock_admin_data():
    """模拟管理员数据"""
    return {
        "username": "admin",
        "email": "admin@example.com",
        "password": "adminpass123",
        "role": "admin"
    }
