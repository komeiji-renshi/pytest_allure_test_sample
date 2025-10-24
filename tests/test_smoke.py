"""
冒烟测试 - 核心功能快速验证
"""
import pytest
import allure
from src.user_management import UserManager
from src.user import User


@allure.feature("冒烟测试")
class TestSmokeTests:
    """冒烟测试类"""
    
    @pytest.mark.smoke
    @allure.story("核心功能")
    @allure.title("测试用户管理核心功能")
    def test_user_management_core_functions(self, temp_user_manager):
        """测试用户管理核心功能"""
        with allure.step("创建用户"):
            user = User("smoke_user", "smoke@example.com", "password123", "user")
            added_user = temp_user_manager.add_user(user)
            assert added_user.user_id is not None
        
        with allure.step("获取用户"):
            retrieved_user = temp_user_manager.get_user("smoke_user")
            assert retrieved_user.username == "smoke_user"
        
        with allure.step("认证用户"):
            auth_user = temp_user_manager.authenticate_user("smoke_user", "password123")
            assert auth_user is not None
        
        with allure.step("更新用户"):
            updated_user = temp_user_manager.update_user("smoke_user", role="admin")
            assert updated_user.role == "admin"
        
        with allure.step("删除用户"):
            result = temp_user_manager.delete_user("smoke_user")
            assert result is True
    
    @pytest.mark.smoke
    @allure.story("系统状态")
    @allure.title("测试系统基本状态")
    def test_system_basic_status(self, temp_user_manager):
        """测试系统基本状态"""
        with allure.step("验证初始状态"):
            assert temp_user_manager.get_user_count() == 0
            assert temp_user_manager.get_active_user_count() == 0
            assert temp_user_manager.get_all_users() == []
        
        with allure.step("添加用户后验证状态"):
            user = User("status_user", "status@example.com", "password123", "user")
            temp_user_manager.add_user(user)
            
            assert temp_user_manager.get_user_count() == 1
            assert temp_user_manager.get_active_user_count() == 1
    
    @pytest.mark.smoke
    @allure.story("数据完整性")
    @allure.title("测试数据完整性")
    def test_data_integrity(self, temp_user_manager):
        """测试数据完整性"""
        with allure.step("创建测试用户"):
            user = User("integrity_user", "integrity@example.com", "password123", "user")
            added_user = temp_user_manager.add_user(user)
        
        with allure.step("验证数据完整性"):
            assert added_user.username == "integrity_user"
            assert added_user.email == "integrity@example.com"
            assert added_user.role == "user"
            assert added_user.is_active is True
            assert added_user.created_at is not None
            assert added_user.user_id is not None
        
        with allure.step("验证密码安全"):
            assert added_user.password != "password123"  # 密码应该被哈希
            assert added_user.verify_password("password123") is True


@allure.feature("冒烟测试 - 边界条件")
class TestSmokeBoundary:
    """冒烟测试边界条件类"""
    
    @pytest.mark.smoke
    @allure.story("边界条件")
    @allure.title("测试空系统操作")
    def test_empty_system_operations(self, temp_user_manager):
        """测试空系统操作"""
        with allure.step("测试空系统搜索"):
            results = temp_user_manager.search_users("anything")
            assert results == []
        
        with allure.step("测试空系统角色查询"):
            admin_users = temp_user_manager.get_users_by_role("admin")
            assert admin_users == []
        
        with allure.step("测试空系统统计"):
            assert temp_user_manager.get_user_count() == 0
            assert temp_user_manager.get_active_user_count() == 0
    
    @pytest.mark.smoke
    @allure.story("边界条件")
    @allure.title("测试单用户系统")
    def test_single_user_system(self, temp_user_manager):
        """测试单用户系统"""
        with allure.step("创建单个用户"):
            user = User("single_user", "single@example.com", "password123", "user")
            temp_user_manager.add_user(user)
        
        with allure.step("验证单用户系统状态"):
            assert temp_user_manager.get_user_count() == 1
            assert temp_user_manager.get_active_user_count() == 1
            
            all_users = temp_user_manager.get_all_users()
            assert len(all_users) == 1
            assert all_users[0].username == "single_user"
        
        with allure.step("验证单用户操作"):
            retrieved_user = temp_user_manager.get_user("single_user")
            assert retrieved_user.username == "single_user"
            
            auth_user = temp_user_manager.authenticate_user("single_user", "password123")
            assert auth_user is not None


@allure.feature("冒烟测试 - 性能验证")
class TestSmokePerformance:
    """冒烟测试性能验证类"""
    
    @pytest.mark.smoke
    @allure.story("性能验证")
    @allure.title("测试基本操作性能")
    def test_basic_operations_performance(self, temp_user_manager):
        """测试基本操作性能"""
        import time
        
        with allure.step("测试用户创建性能"):
            start_time = time.time()
            
            user = User("perf_user", "perf@example.com", "password123", "user")
            temp_user_manager.add_user(user)
            
            end_time = time.time()
            creation_time = end_time - start_time
            
            assert creation_time < 1.0  # 创建用户应该在1秒内完成
        
        with allure.step("测试用户认证性能"):
            start_time = time.time()
            
            auth_user = temp_user_manager.authenticate_user("perf_user", "password123")
            
            end_time = time.time()
            auth_time = end_time - start_time
            
            assert auth_time < 0.5  # 认证应该在0.5秒内完成
            assert auth_user is not None
        
        with allure.step("测试用户搜索性能"):
            start_time = time.time()
            
            results = temp_user_manager.search_users("perf")
            
            end_time = time.time()
            search_time = end_time - start_time
            
            assert search_time < 0.5  # 搜索应该在0.5秒内完成
            assert len(results) == 1
