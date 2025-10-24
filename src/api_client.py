"""
API客户端模拟
"""
import requests
import json
from typing import Dict, Any, Optional
from .exceptions import AuthenticationError
from .logger import get_logger

# 获取日志器
logger = get_logger("api_client")


class APIClient:
    """API客户端"""
    
    def __init__(self, base_url: str, timeout: int = 30):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        self.auth_token: Optional[str] = None
        logger.info(f"初始化API客户端，基础URL: {self.base_url}, 超时时间: {timeout}秒")
    
    def _get_headers(self, additional_headers: Dict[str, str] = None) -> Dict[str, str]:
        """获取请求头"""
        headers = {
            'Content-Type': 'application/json',
            'User-Agent': 'UserManagement-API-Client/1.0'
        }
        
        if self.auth_token:
            headers['Authorization'] = f'Bearer {self.auth_token}'
        
        if additional_headers:
            headers.update(additional_headers)
        
        return headers
    
    def _make_request(self, method: str, endpoint: str, data: Dict[str, Any] = None, 
                     params: Dict[str, Any] = None) -> requests.Response:
        """发送HTTP请求"""
        url = f"{self.base_url}{endpoint}"
        headers = self._get_headers()
        
        logger.debug(f"发送HTTP请求: {method} {url}")
        if data:
            logger.debug(f"请求数据: {data}")
        if params:
            logger.debug(f"请求参数: {params}")
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                headers=headers,
                json=data,
                params=params,
                timeout=self.timeout
            )
            logger.debug(f"响应状态码: {response.status_code}")
            return response
        except requests.exceptions.RequestException as e:
            logger.error(f"API请求失败: {e}")
            raise ConnectionError(f"API请求失败: {e}")
    
    def login(self, username: str, password: str) -> Dict[str, Any]:
        """用户登录"""
        data = {
            'username': username,
            'password': password
        }
        
        response = self._make_request('POST', '/api/auth/login', data=data)
        
        if response.status_code == 200:
            result = response.json()
            self.auth_token = result.get('token')
            return result
        elif response.status_code == 401:
            raise AuthenticationError("用户名或密码错误")
        else:
            raise Exception(f"登录失败: {response.status_code}")
    
    def logout(self) -> bool:
        """用户登出"""
        response = self._make_request('POST', '/api/auth/logout')
        self.auth_token = None
        return response.status_code == 200
    
    def get_users(self, page: int = 1, limit: int = 10) -> Dict[str, Any]:
        """获取用户列表"""
        params = {'page': page, 'limit': limit}
        response = self._make_request('GET', '/api/users', params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"获取用户列表失败: {response.status_code}")
    
    def get_user(self, user_id: int) -> Dict[str, Any]:
        """获取单个用户"""
        response = self._make_request('GET', f'/api/users/{user_id}')
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            raise Exception("用户不存在")
        else:
            raise Exception(f"获取用户失败: {response.status_code}")
    
    def create_user(self, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """创建用户"""
        response = self._make_request('POST', '/api/users', data=user_data)
        
        if response.status_code == 201:
            return response.json()
        elif response.status_code == 400:
            raise Exception("用户数据无效")
        elif response.status_code == 409:
            raise Exception("用户已存在")
        else:
            raise Exception(f"创建用户失败: {response.status_code}")
    
    def update_user(self, user_id: int, user_data: Dict[str, Any]) -> Dict[str, Any]:
        """更新用户"""
        response = self._make_request('PUT', f'/api/users/{user_id}', data=user_data)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            raise Exception("用户不存在")
        else:
            raise Exception(f"更新用户失败: {response.status_code}")
    
    def delete_user(self, user_id: int) -> bool:
        """删除用户"""
        response = self._make_request('DELETE', f'/api/users/{user_id}')
        
        if response.status_code == 200:
            return True
        elif response.status_code == 404:
            raise Exception("用户不存在")
        else:
            raise Exception(f"删除用户失败: {response.status_code}")
    
    def search_users(self, keyword: str, page: int = 1, limit: int = 10) -> Dict[str, Any]:
        """搜索用户"""
        params = {'keyword': keyword, 'page': page, 'limit': limit}
        response = self._make_request('GET', '/api/users/search', params=params)
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"搜索用户失败: {response.status_code}")
    
    def get_user_statistics(self) -> Dict[str, Any]:
        """获取用户统计信息"""
        response = self._make_request('GET', '/api/users/statistics')
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"获取用户统计失败: {response.status_code}")
    
    def health_check(self) -> Dict[str, Any]:
        """健康检查"""
        response = self._make_request('GET', '/api/health')
        
        if response.status_code == 200:
            return response.json()
        else:
            raise Exception(f"健康检查失败: {response.status_code}")
