"""
pytest配置文件 - 全局fixture和配置
"""
import pytest
import allure
import os
import sys
from typing import Generator
from datetime import datetime

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.user_management import UserManager, User
from src.api_client import APIClient


@pytest.fixture(scope="session")
def allure_environment():
    """设置allure环境信息"""
    yield
    # 在测试会话结束后生成环境信息
    env_info = {
        "Python版本": sys.version,
        "pytest版本": pytest.__version__,
        "操作系统": os.name,
        "测试时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    allure_dir = "allure-results"
    os.makedirs(allure_dir, exist_ok=True)
    
    with open(os.path.join(allure_dir, "environment.properties"), "w", encoding="utf-8") as f:
        for key, value in env_info.items():
            f.write(f"{key}={value}\n")


@pytest.fixture(scope="function")
def user_manager() -> Generator[UserManager, None, None]:
    """用户管理器fixture"""
    manager = UserManager()
    yield manager
    # 清理测试数据
    manager.clear_all_users()


@pytest.fixture(scope="function")
def api_client() -> APIClient:
    """API客户端fixture"""
    return APIClient(base_url="http://localhost:8000")


@pytest.fixture(scope="function")
def sample_user() -> User:
    """示例用户fixture"""
    return User(
        username="testuser",
        email="test@example.com",
        password="password123",
        role="user"
    )


@pytest.fixture(scope="function")
def admin_user() -> User:
    """管理员用户fixture"""
    return User(
        username="admin",
        email="admin@example.com",
        password="admin123",
        role="admin"
    )


@pytest.fixture(scope="function")
def multiple_users(user_manager: UserManager) -> list[User]:
    """多个用户fixture"""
    users = []
    for i in range(5):
        user = User(
            username=f"user{i}",
            email=f"user{i}@example.com",
            password=f"password{i}",
            role="user"
        )
        users.append(user)
        user_manager.add_user(user)
    return users


@pytest.fixture(autouse=True)
def test_logging():
    """自动记录测试日志"""
    with allure.step("测试开始"):
        allure.attach("测试开始时间", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    yield
    with allure.step("测试结束"):
        allure.attach("测试结束时间", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))


@pytest.fixture
def mock_api_response():
    """模拟API响应"""
    import requests_mock
    with requests_mock.Mocker() as m:
        yield m


# 钩子函数
def pytest_configure(config):
    """pytest配置钩子"""
    config.addinivalue_line(
        "markers", "smoke: 冒烟测试"
    )
    config.addinivalue_line(
        "markers", "regression: 回归测试"
    )
    config.addinivalue_line(
        "markers", "login: 登录相关测试"
    )
    config.addinivalue_line(
        "markers", "user: 用户管理测试"
    )
    config.addinivalue_line(
        "markers", "admin: 管理员功能测试"
    )


def pytest_collection_modifyitems(config, items):
    """修改测试收集项"""
    for item in items:
        # 为所有测试添加allure标签
        if not hasattr(item, 'allure_labels'):
            item.allure_labels = []
        
        # 根据测试名称自动添加标记
        if "login" in item.name.lower():
            item.add_marker(pytest.mark.login)
        if "user" in item.name.lower():
            item.add_marker(pytest.mark.user)
        if "admin" in item.name.lower():
            item.add_marker(pytest.mark.admin)


def pytest_runtest_setup(item):
    """测试运行前设置"""
    # 添加allure测试描述
    if hasattr(item, 'function'):
        allure.dynamic.description(f"测试方法: {item.name}")


def pytest_runtest_teardown(item, nextitem):
    """测试运行后清理"""
    pass


# 自定义pytest插件
class AllureReporter:
    def pytest_runtest_logreport(self, report):
        if report.when == "call":
            if report.outcome == "failed":
                allure.attach(
                    report.longreprtext,
                    name="测试失败详情",
                    attachment_type=allure.attachment_type.TEXT
                )
