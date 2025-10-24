"""
集成测试 - 用户管理系统集成测试
"""
import pytest
import allure
from src.user_management import UserManager
from src.user import User
from src.exceptions import UserNotFoundError, UserAlreadyExistsError


@allure.feature("集成测试")
class TestUserManagementIntegration:
    """用户管理系统集成测试类"""
    
    @allure.story("完整用户流程")
    @allure.title("测试完整的用户生命周期")
    def test_complete_user_lifecycle(self, temp_user_manager):
        """测试完整的用户生命周期"""
        # 创建用户
        with allure.step("创建新用户"):
            user = User(
                username="lifecycle_user",
                email="lifecycle@example.com",
                password="password123",
                role="user"
            )
            added_user = temp_user_manager.add_user(user)
            assert added_user.user_id is not None
        
        # 认证用户
        with allure.step("认证用户"):
            authenticated_user = temp_user_manager.authenticate_user(
                "lifecycle_user", "password123"
            )
            assert authenticated_user is not None
            assert authenticated_user.last_login is not None
        
        # 更新用户信息
        with allure.step("更新用户信息"):
            updated_user = temp_user_manager.update_user(
                "lifecycle_user",
                role="admin",
                email="updated@example.com"
            )
            assert updated_user.role == "admin"
            assert updated_user.email == "updated@example.com"
        
        # 搜索用户
        with allure.step("搜索用户"):
            search_results = temp_user_manager.search_users("lifecycle")
            assert len(search_results) == 1
            assert search_results[0].username == "lifecycle_user"
        
        # 获取用户统计
        with allure.step("获取用户统计"):
            total_count = temp_user_manager.get_user_count()
            active_count = temp_user_manager.get_active_user_count()
            assert total_count == 1
            assert active_count == 1
        
        # 删除用户
        with allure.step("删除用户"):
            delete_result = temp_user_manager.delete_user("lifecycle_user")
            assert delete_result is True
            assert temp_user_manager.get_user_count() == 0
    
    @allure.story("多用户管理")
    @allure.title("测试多用户管理场景")
    def test_multiple_users_management(self, temp_user_manager):
        """测试多用户管理场景"""
        # 创建不同类型的用户
        with allure.step("创建不同类型的用户"):
            users_data = [
                {"username": "admin1", "email": "admin1@example.com", "password": "admin123", "role": "admin"},
                {"username": "user1", "email": "user1@example.com", "password": "user123", "role": "user"},
                {"username": "user2", "email": "user2@example.com", "password": "user456", "role": "user"},
                {"username": "moderator1", "email": "mod1@example.com", "password": "mod123", "role": "moderator"},
            ]
            
            created_users = []
            for user_data in users_data:
                user = User(**user_data)
                added_user = temp_user_manager.add_user(user)
                created_users.append(added_user)
        
        # 测试按角色获取用户
        with allure.step("按角色获取用户"):
            admin_users = temp_user_manager.get_users_by_role("admin")
            user_users = temp_user_manager.get_users_by_role("user")
            moderator_users = temp_user_manager.get_users_by_role("moderator")
            
            assert len(admin_users) == 1
            assert len(user_users) == 2
            assert len(moderator_users) == 1
        
        # 测试用户搜索
        with allure.step("测试用户搜索功能"):
            search_results = temp_user_manager.search_users("admin")
            assert len(search_results) == 1
            
            search_results = temp_user_manager.search_users("user")
            assert len(search_results) == 2
        
        # 测试批量认证
        with allure.step("测试批量用户认证"):
            auth_results = []
            for user_data in users_data:
                result = temp_user_manager.authenticate_user(
                    user_data["username"], user_data["password"]
                )
                auth_results.append(result)
            
            assert all(result is not None for result in auth_results)
        
        # 测试批量更新
        with allure.step("批量更新用户状态"):
            for user in created_users:
                if user.role == "user":
                    temp_user_manager.update_user(user.username, is_active=False)
            
            active_count = temp_user_manager.get_active_user_count()
            assert active_count == 2  # admin和moderator仍然活跃
    
    @allure.story("数据持久化")
    @allure.title("测试数据持久化和恢复")
    def test_data_persistence(self, temp_user_manager):
        """测试数据持久化和恢复"""
        # 创建用户
        with allure.step("创建测试用户"):
            user = User(
                username="persistence_user",
                email="persistence@example.com",
                password="password123",
                role="user"
            )
            temp_user_manager.add_user(user)
            assert temp_user_manager.get_user_count() == 1
        
        # 保存数据
        with allure.step("保存用户数据"):
            temp_user_manager.save_users()
        
        # 创建新的管理器实例（模拟重启）
        with allure.step("创建新的管理器实例"):
            new_manager = UserManager(data_file=temp_user_manager.data_file)
        
        # 验证数据恢复
        with allure.step("验证数据恢复"):
            assert new_manager.get_user_count() == 1
            retrieved_user = new_manager.get_user("persistence_user")
            assert retrieved_user.email == "persistence@example.com"
            assert retrieved_user.role == "user"
    
    @allure.story("错误处理")
    @allure.title("测试错误处理和恢复")
    def test_error_handling_and_recovery(self, temp_user_manager):
        """测试错误处理和恢复"""
        # 测试添加重复用户
        with allure.step("测试添加重复用户错误"):
            user1 = User("duplicate_user", "user1@example.com", "password123", "user")
            user2 = User("duplicate_user", "user2@example.com", "password456", "admin")
            
            temp_user_manager.add_user(user1)
            
            with pytest.raises(UserAlreadyExistsError):
                temp_user_manager.add_user(user2)
        
        # 测试获取不存在的用户
        with allure.step("测试获取不存在用户错误"):
            with pytest.raises(UserNotFoundError):
                temp_user_manager.get_user("nonexistent_user")
        
        # 测试更新不存在的用户
        with allure.step("测试更新不存在用户错误"):
            with pytest.raises(UserNotFoundError):
                temp_user_manager.update_user("nonexistent_user", role="admin")
        
        # 测试删除不存在的用户
        with allure.step("测试删除不存在用户错误"):
            with pytest.raises(UserNotFoundError):
                temp_user_manager.delete_user("nonexistent_user")
        
        # 验证系统状态仍然正常
        with allure.step("验证系统状态正常"):
            assert temp_user_manager.get_user_count() == 1
            user = temp_user_manager.get_user("duplicate_user")
            assert user.email == "user1@example.com"
    
    @allure.story("性能测试")
    @allure.title("测试系统性能")
    def test_system_performance(self, temp_user_manager):
        """测试系统性能"""
        import time
        
        # 测试大量用户创建性能
        with allure.step("测试大量用户创建性能"):
            start_time = time.time()
            
            for i in range(50):
                user = User(
                    username=f"perf_user_{i}",
                    email=f"perf{i}@example.com",
                    password=f"password{i}",
                    role="user"
                )
                temp_user_manager.add_user(user)
            
            end_time = time.time()
            creation_time = end_time - start_time
            
            assert temp_user_manager.get_user_count() == 50
            assert creation_time < 5.0  # 应该在5秒内完成
        
        # 测试搜索性能
        with allure.step("测试搜索性能"):
            start_time = time.time()
            results = temp_user_manager.search_users("perf_user_25")
            end_time = time.time()
            search_time = end_time - start_time
            
            assert len(results) == 1
            assert search_time < 1.0  # 搜索应该在1秒内完成
        
        # 测试批量认证性能
        with allure.step("测试批量认证性能"):
            start_time = time.time()
            
            auth_count = 0
            for i in range(50):
                if temp_user_manager.authenticate_user(f"perf_user_{i}", f"password{i}"):
                    auth_count += 1
            
            end_time = time.time()
            auth_time = end_time - start_time
            
            assert auth_count == 50
            assert auth_time < 3.0  # 认证应该在3秒内完成


@allure.feature("集成测试边界")
class TestIntegrationBoundary:
    """集成测试边界测试类"""
    
    @allure.story("边界条件")
    @allure.title("测试系统边界条件")
    def test_system_boundary_conditions(self, temp_user_manager):
        """测试系统边界条件"""
        # 测试空系统操作
        with allure.step("测试空系统操作"):
            assert temp_user_manager.get_all_users() == []
            assert temp_user_manager.get_users_by_role("admin") == []
            assert temp_user_manager.search_users("anything") == []
        
        # 测试单用户系统
        with allure.step("测试单用户系统"):
            user = User("single_user", "single@example.com", "password123", "user")
            temp_user_manager.add_user(user)
            
            assert temp_user_manager.get_user_count() == 1
            assert temp_user_manager.get_active_user_count() == 1
            
            # 删除唯一用户
            temp_user_manager.delete_user("single_user")
            assert temp_user_manager.get_user_count() == 0
    
    @allure.story("边界条件")
    @allure.title("测试极端数据条件")
    def test_extreme_data_conditions(self, temp_user_manager):
        """测试极端数据条件"""
        # 测试极长用户名
        with allure.step("测试极长用户名"):
            long_username = "a" * 1000
            user = User(long_username, "long@example.com", "password123", "user")
            added_user = temp_user_manager.add_user(user)
            assert added_user.username == long_username
        
        # 测试特殊字符处理
        with allure.step("测试特殊字符处理"):
            special_user = User("user@#$%", "special@example.com", "!@#$%^&*()", "user")
            added_user = temp_user_manager.add_user(special_user)
            assert added_user.username == "user@#$%"
            assert added_user.verify_password("!@#$%^&*()")
