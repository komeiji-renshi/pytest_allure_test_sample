"""
参数化测试 - 展示pytest参数化功能
"""
import pytest
import allure
from src.user_management import UserManager
from src.user import User
from src.exceptions import UserNotFoundError, UserAlreadyExistsError, InvalidUserDataError


@allure.feature("参数化测试")
class TestParametrizedUserManagement:
    """参数化用户管理测试类"""
    
    @pytest.mark.parametrize("username,email,password,role,expected_role", [
        ("user1", "user1@example.com", "password123", "user", "user"),
        ("admin1", "admin1@example.com", "admin123", "admin", "admin"),
        ("moderator1", "mod1@example.com", "mod123", "moderator", "moderator"),
        ("guest1", "guest1@example.com", "guest123", "guest", "guest"),
    ])
    @allure.story("用户创建参数化测试")
    @allure.title("测试不同角色用户创建 - {username}")
    def test_create_users_with_different_roles(self, temp_user_manager, username, email, password, role, expected_role):
        """测试不同角色用户创建"""
        with allure.step(f"创建{role}角色用户"):
            user = User(username=username, email=email, password=password, role=role)
            added_user = temp_user_manager.add_user(user)
        
        with allure.step("验证用户创建成功"):
            assert added_user.username == username
            assert added_user.email == email
            assert added_user.role == expected_role
            assert added_user.user_id is not None
    
    @pytest.mark.parametrize("username,password,should_authenticate", [
        ("validuser", "correctpassword", True),
        ("validuser", "wrongpassword", False),
        ("nonexistentuser", "anypassword", False),
    ])
    @allure.story("用户认证参数化测试")
    @allure.title("测试用户认证 - {username}")
    def test_user_authentication_scenarios(self, temp_user_manager, username, password, should_authenticate):
        """测试用户认证场景"""
        # 创建测试用户
        test_user = User("validuser", "test@example.com", "correctpassword", "user")
        temp_user_manager.add_user(test_user)
        
        with allure.step(f"测试用户认证: {username}"):
            auth_user = temp_user_manager.authenticate_user(username, password)
        
        with allure.step("验证认证结果"):
            if should_authenticate:
                assert auth_user is not None
                assert auth_user.username == username
            else:
                assert auth_user is None
    
    @pytest.mark.parametrize("search_keyword,expected_count", [
        ("user", 3),
        ("admin", 1),
        ("test", 4),
        ("nonexistent", 0),
    ])
    @allure.story("用户搜索参数化测试")
    @allure.title("测试用户搜索 - 关键词: {search_keyword}")
    def test_user_search_scenarios(self, temp_user_manager, search_keyword, expected_count):
        """测试用户搜索场景"""
        # 创建测试用户
        test_users = [
            User("testuser1", "testuser1@example.com", "password123", "user"),
            User("testuser2", "testuser2@example.com", "password123", "user"),
            User("testadmin", "admin@example.com", "password123", "admin"),
            User("testuser3", "testuser3@example.com", "password123", "user"),
        ]
        
        for user in test_users:
            temp_user_manager.add_user(user)
        
        with allure.step(f"搜索关键词: {search_keyword}"):
            results = temp_user_manager.search_users(search_keyword)
        
        with allure.step("验证搜索结果"):
            assert len(results) == expected_count
    
    @pytest.mark.parametrize("role,expected_count", [
        ("user", 3),
        ("admin", 1),
        ("moderator", 2),
        ("guest", 0),
    ])
    @allure.story("角色过滤参数化测试")
    @allure.title("测试按角色过滤用户 - 角色: {role}")
    def test_filter_users_by_role(self, temp_user_manager, role, expected_count):
        """测试按角色过滤用户"""
        # 创建测试用户
        test_users = [
            User("user1", "user1@example.com", "password123", "user"),
            User("user2", "user2@example.com", "password123", "user"),
            User("user3", "user3@example.com", "password123", "user"),
            User("admin1", "admin1@example.com", "password123", "admin"),
            User("mod1", "mod1@example.com", "password123", "moderator"),
            User("mod2", "mod2@example.com", "password123", "moderator"),
        ]
        
        for user in test_users:
            temp_user_manager.add_user(user)
        
        with allure.step(f"按角色过滤: {role}"):
            results = temp_user_manager.get_users_by_role(role)
        
        with allure.step("验证过滤结果"):
            assert len(results) == expected_count
            for user in results:
                assert user.role == role


@allure.feature("参数化测试 - 边界条件")
class TestParametrizedBoundary:
    """参数化边界条件测试类"""
    
    @pytest.mark.parametrize("username,email,password,should_raise_error", [
        ("", "valid@example.com", "password123", True),  # 空用户名
        ("validuser", "", "password123", True),  # 空邮箱
        ("validuser", "invalid-email", "password123", True),  # 无效邮箱
        ("ab", "valid@example.com", "password123", True),  # 用户名太短
        ("validuser", "valid@example.com", "password123", False),  # 有效用户
    ])
    @allure.story("用户数据验证参数化测试")
    @allure.title("测试用户数据验证 - 用户名: {username}")
    def test_user_data_validation(self, temp_user_manager, username, email, password, should_raise_error):
        """测试用户数据验证"""
        user = User(username=username, email=email, password=password, role="user")
        
        with allure.step(f"测试用户数据: {username}"):
            if should_raise_error:
                with pytest.raises(InvalidUserDataError):
                    temp_user_manager.add_user(user)
            else:
                added_user = temp_user_manager.add_user(user)
                assert added_user.username == username
    
    @pytest.mark.parametrize("password,should_verify", [
        ("correctpassword", True),
        ("wrongpassword", False),
        ("", False),
        ("CORRECTPASSWORD", False),  # 大小写敏感
        ("correctpassword ", False),  # 尾部空格
        (" correctpassword", False),  # 前导空格
    ])
    @allure.story("密码验证参数化测试")
    @allure.title("测试密码验证 - 密码: {password}")
    def test_password_verification(self, temp_user_manager, password, should_verify):
        """测试密码验证"""
        # 创建测试用户
        test_user = User("passworduser", "password@example.com", "correctpassword", "user")
        temp_user_manager.add_user(test_user)
        
        with allure.step(f"验证密码: {password}"):
            retrieved_user = temp_user_manager.get_user("passworduser")
            result = retrieved_user.verify_password(password)
        
        with allure.step("验证密码验证结果"):
            assert result == should_verify


@allure.feature("参数化测试 - 性能测试")
class TestParametrizedPerformance:
    """参数化性能测试类"""
    
    @pytest.mark.parametrize("user_count", [10, 50, 100])
    @allure.story("批量用户操作性能测试")
    @allure.title("测试批量用户操作性能 - 用户数量: {user_count}")
    def test_batch_user_operations_performance(self, temp_user_manager, user_count):
        """测试批量用户操作性能"""
        import time
        
        with allure.step(f"创建{user_count}个用户"):
            start_time = time.time()
            
            for i in range(user_count):
                user = User(f"batchuser{i}", f"batch{i}@example.com", "password123", "user")
                temp_user_manager.add_user(user)
            
            end_time = time.time()
            creation_time = end_time - start_time
        
        with allure.step("验证创建性能"):
            assert temp_user_manager.get_user_count() == user_count
            assert creation_time < 10.0  # 应该在10秒内完成
        
        with allure.step("测试搜索性能"):
            start_time = time.time()
            results = temp_user_manager.search_users("batch")
            end_time = time.time()
            search_time = end_time - start_time
            
            assert len(results) == user_count
            assert search_time < 2.0  # 搜索应该在2秒内完成
        
        with allure.step("测试批量认证性能"):
            start_time = time.time()
            auth_count = 0
            for i in range(user_count):
                if temp_user_manager.authenticate_user(f"batchuser{i}", "password123"):
                    auth_count += 1
            end_time = time.time()
            auth_time = end_time - start_time
            
            assert auth_count == user_count
            assert auth_time < 5.0  # 批量认证应该在5秒内完成


@allure.feature("参数化测试 - 组合测试")
class TestParametrizedCombinations:
    """参数化组合测试类"""
    
    @pytest.mark.parametrize("username,role", [
        ("user1", "user"),
        ("admin1", "admin"),
        ("moderator1", "moderator"),
    ])
    @pytest.mark.parametrize("is_active", [True, False])
    @allure.story("用户状态组合测试")
    @allure.title("测试用户状态组合 - 用户: {username}, 角色: {role}, 活跃: {is_active}")
    def test_user_state_combinations(self, temp_user_manager, username, role, is_active):
        """测试用户状态组合"""
        with allure.step(f"创建用户: {username}, 角色: {role}, 活跃: {is_active}"):
            user = User(username=username, email=f"{username}@example.com", password="password123", role=role)
            added_user = temp_user_manager.add_user(user)
            
            # 更新用户状态
            updated_user = temp_user_manager.update_user(username, is_active=is_active)
        
        with allure.step("验证用户状态"):
            assert updated_user.username == username
            assert updated_user.role == role
            assert updated_user.is_active == is_active
        
        with allure.step("验证用户统计"):
            total_count = temp_user_manager.get_user_count()
            active_count = temp_user_manager.get_active_user_count()
            
            assert total_count >= 1
            if is_active:
                assert active_count >= 1
            else:
                # 非活跃用户不应该计入活跃用户数
                pass
