"""
API测试 - 模拟API客户端测试
"""
import pytest
import allure
import requests_mock
import requests
from src.api_client import APIClient
from src.exceptions import AuthenticationError


@allure.feature("API测试")
class TestAPIClient:
    """API客户端测试类"""
    
    @allure.story("用户认证")
    @allure.title("测试用户登录成功")
    def test_login_success(self, mock_api_response):
        """测试用户登录成功"""
        api_client = APIClient("http://localhost:8000")
        
        with allure.step("模拟登录成功响应"):
            mock_api_response.post(
                "http://localhost:8000/api/auth/login",
                json={
                    "token": "test_token_123",
                    "user": {
                        "username": "testuser",
                        "email": "test@example.com",
                        "role": "user"
                    }
                },
                status_code=200
            )
        
        with allure.step("执行登录"):
            result = api_client.login("testuser", "password123")
        
        with allure.step("验证登录结果"):
            assert result["token"] == "test_token_123"
            assert api_client.auth_token == "test_token_123"
    
    @allure.story("用户认证")
    @allure.title("测试用户登录失败")
    def test_login_failure(self, mock_api_response):
        """测试用户登录失败"""
        api_client = APIClient("http://localhost:8000")
        
        with allure.step("模拟登录失败响应"):
            mock_api_response.post(
                "http://localhost:8000/api/auth/login",
                status_code=401
            )
        
        with allure.step("执行登录并验证失败"):
            with pytest.raises(AuthenticationError):
                api_client.login("testuser", "wrongpassword")
    
    @allure.story("用户认证")
    @allure.title("测试用户登出")
    def test_logout(self, mock_api_response):
        """测试用户登出"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟登出响应"):
            mock_api_response.post(
                "http://localhost:8000/api/auth/logout",
                status_code=200
            )
        
        with allure.step("执行登出"):
            result = api_client.logout()
        
        with allure.step("验证登出结果"):
            assert result is True
            assert api_client.auth_token is None
    
    @allure.story("用户管理")
    @allure.title("测试获取用户列表")
    def test_get_users(self, mock_api_response):
        """测试获取用户列表"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟用户列表响应"):
            mock_api_response.get(
                "http://localhost:8000/api/users",
                json={
                    "users": [
                        {"id": 1, "username": "user1", "email": "user1@example.com"},
                        {"id": 2, "username": "user2", "email": "user2@example.com"}
                    ],
                    "total": 2,
                    "page": 1,
                    "limit": 10
                },
                status_code=200
            )
        
        with allure.step("获取用户列表"):
            result = api_client.get_users(page=1, limit=10)
        
        with allure.step("验证用户列表结果"):
            assert len(result["users"]) == 2
            assert result["total"] == 2
            assert result["users"][0]["username"] == "user1"
    
    @allure.story("用户管理")
    @allure.title("测试获取单个用户")
    def test_get_user(self, mock_api_response):
        """测试获取单个用户"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟用户详情响应"):
            mock_api_response.get(
                "http://localhost:8000/api/users/1",
                json={
                    "id": 1,
                    "username": "testuser",
                    "email": "test@example.com",
                    "role": "user",
                    "is_active": True
                },
                status_code=200
            )
        
        with allure.step("获取用户详情"):
            result = api_client.get_user(1)
        
        with allure.step("验证用户详情结果"):
            assert result["username"] == "testuser"
            assert result["email"] == "test@example.com"
            assert result["role"] == "user"
    
    @allure.story("用户管理")
    @allure.title("测试创建用户")
    def test_create_user(self, mock_api_response):
        """测试创建用户"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟创建用户响应"):
            mock_api_response.post(
                "http://localhost:8000/api/users",
                json={
                    "id": 3,
                    "username": "newuser",
                    "email": "newuser@example.com",
                    "role": "user",
                    "is_active": True
                },
                status_code=201
            )
        
        with allure.step("创建用户"):
            user_data = {
                "username": "newuser",
                "email": "newuser@example.com",
                "password": "password123",
                "role": "user"
            }
            result = api_client.create_user(user_data)
        
        with allure.step("验证创建用户结果"):
            assert result["username"] == "newuser"
            assert result["id"] == 3
    
    @allure.story("用户管理")
    @allure.title("测试更新用户")
    def test_update_user(self, mock_api_response):
        """测试更新用户"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟更新用户响应"):
            mock_api_response.put(
                "http://localhost:8000/api/users/1",
                json={
                    "id": 1,
                    "username": "updateduser",
                    "email": "updated@example.com",
                    "role": "admin",
                    "is_active": True
                },
                status_code=200
            )
        
        with allure.step("更新用户"):
            user_data = {
                "email": "updated@example.com",
                "role": "admin"
            }
            result = api_client.update_user(1, user_data)
        
        with allure.step("验证更新用户结果"):
            assert result["email"] == "updated@example.com"
            assert result["role"] == "admin"
    
    @allure.story("用户管理")
    @allure.title("测试删除用户")
    def test_delete_user(self, mock_api_response):
        """测试删除用户"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟删除用户响应"):
            mock_api_response.delete(
                "http://localhost:8000/api/users/1",
                status_code=200
            )
        
        with allure.step("删除用户"):
            result = api_client.delete_user(1)
        
        with allure.step("验证删除用户结果"):
            assert result is True
    
    @allure.story("用户搜索")
    @allure.title("测试搜索用户")
    def test_search_users(self, mock_api_response):
        """测试搜索用户"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟搜索用户响应"):
            mock_api_response.get(
                "http://localhost:8000/api/users/search",
                json={
                    "users": [
                        {"id": 1, "username": "testuser", "email": "test@example.com"}
                    ],
                    "total": 1,
                    "page": 1,
                    "limit": 10
                },
                status_code=200
            )
        
        with allure.step("搜索用户"):
            result = api_client.search_users("test", page=1, limit=10)
        
        with allure.step("验证搜索用户结果"):
            assert len(result["users"]) == 1
            assert result["users"][0]["username"] == "testuser"
    
    @allure.story("系统监控")
    @allure.title("测试健康检查")
    def test_health_check(self, mock_api_response):
        """测试健康检查"""
        api_client = APIClient("http://localhost:8000")
        
        with allure.step("模拟健康检查响应"):
            mock_api_response.get(
                "http://localhost:8000/api/health",
                json={
                    "status": "healthy",
                    "timestamp": "2023-01-01T00:00:00Z",
                    "version": "1.0.0"
                },
                status_code=200
            )
        
        with allure.step("执行健康检查"):
            result = api_client.health_check()
        
        with allure.step("验证健康检查结果"):
            assert result["status"] == "healthy"
            assert result["version"] == "1.0.0"
    
    @allure.story("系统监控")
    @allure.title("测试用户统计")
    def test_get_user_statistics(self, mock_api_response):
        """测试用户统计"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟用户统计响应"):
            mock_api_response.get(
                "http://localhost:8000/api/users/statistics",
                json={
                    "total_users": 100,
                    "active_users": 95,
                    "admin_users": 5,
                    "user_users": 90,
                    "new_users_today": 3
                },
                status_code=200
            )
        
        with allure.step("获取用户统计"):
            result = api_client.get_user_statistics()
        
        with allure.step("验证用户统计结果"):
            assert result["total_users"] == 100
            assert result["active_users"] == 95
            assert result["admin_users"] == 5


@allure.feature("API错误处理")
class TestAPIErrorHandling:
    """API错误处理测试类"""
    
    @allure.story("错误处理")
    @allure.title("测试API连接错误")
    def test_api_connection_error(self):
        """测试API连接错误"""
        api_client = APIClient("http://nonexistent-server:8000")
        
        with allure.step("测试连接错误处理"):
            with pytest.raises(ConnectionError):
                api_client.health_check()
    
    @allure.story("错误处理")
    @allure.title("测试API认证错误")
    def test_api_authentication_error(self, mock_api_response):
        """测试API认证错误"""
        api_client = APIClient("http://localhost:8000")
        
        with allure.step("模拟认证错误响应"):
            mock_api_response.get(
                "http://localhost:8000/api/users",
                status_code=401
            )
        
        with allure.step("测试认证错误处理"):
            with pytest.raises(Exception) as exc_info:
                api_client.get_users()
            assert "401" in str(exc_info.value)
    
    @allure.story("错误处理")
    @allure.title("测试API服务器错误")
    def test_api_server_error(self, mock_api_response):
        """测试API服务器错误"""
        api_client = APIClient("http://localhost:8000")
        api_client.auth_token = "test_token_123"
        
        with allure.step("模拟服务器错误响应"):
            mock_api_response.get(
                "http://localhost:8000/api/users",
                status_code=500
            )
        
        with allure.step("测试服务器错误处理"):
            with pytest.raises(Exception) as exc_info:
                api_client.get_users()
            assert "500" in str(exc_info.value)
    
    @allure.story("错误处理")
    @allure.title("测试API超时")
    def test_api_timeout(self, mock_api_response):
        """测试API超时"""
        api_client = APIClient("http://localhost:8000", timeout=1)
        
        with allure.step("模拟超时响应"):
            mock_api_response.get(
                "http://localhost:8000/api/health",
                exc=requests.exceptions.ConnectTimeout
            )
        
        with allure.step("测试超时处理"):
            with pytest.raises(ConnectionError):
                api_client.health_check()


@allure.feature("API集成测试")
class TestAPIIntegration:
    """API集成测试类"""
    
    @allure.story("完整API流程")
    @allure.title("测试完整的API使用流程")
    def test_complete_api_workflow(self, mock_api_response):
        """测试完整的API使用流程"""
        api_client = APIClient("http://localhost:8000")
        
        with allure.step("1. 健康检查"):
            mock_api_response.get(
                "http://localhost:8000/api/health",
                json={"status": "healthy"},
                status_code=200
            )
            health_result = api_client.health_check()
            assert health_result["status"] == "healthy"
        
        with allure.step("2. 用户登录"):
            mock_api_response.post(
                "http://localhost:8000/api/auth/login",
                json={"token": "test_token", "user": {"username": "testuser"}},
                status_code=200
            )
            login_result = api_client.login("testuser", "password123")
            assert login_result["token"] == "test_token"
        
        with allure.step("3. 获取用户列表"):
            mock_api_response.get(
                "http://localhost:8000/api/users",
                json={"users": [], "total": 0},
                status_code=200
            )
            users_result = api_client.get_users()
            assert users_result["total"] == 0
        
        with allure.step("4. 创建用户"):
            mock_api_response.post(
                "http://localhost:8000/api/users",
                json={"id": 1, "username": "newuser"},
                status_code=201
            )
            create_result = api_client.create_user({
                "username": "newuser",
                "email": "newuser@example.com",
                "password": "password123"
            })
            assert create_result["id"] == 1
        
        with allure.step("5. 用户登出"):
            mock_api_response.post(
                "http://localhost:8000/api/auth/logout",
                status_code=200
            )
            logout_result = api_client.logout()
            assert logout_result is True
