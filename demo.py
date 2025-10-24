#!/usr/bin/env python3
"""
pytest + allure 演示脚本
展示用户管理系统的基本功能
"""
import sys
import os

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.user_management import UserManager
from src.user import User
from src.exceptions import UserNotFoundError, UserAlreadyExistsError


def demo_user_management():
    """演示用户管理系统功能"""
    print("🎯 pytest + allure 演示项目")
    print("=" * 50)
    
    # 创建用户管理器
    user_manager = UserManager()
    
    print("\n📝 1. 创建用户")
    try:
        # 创建普通用户
        user1 = User("demo_user", "demo@example.com", "password123", "user")
        added_user1 = user_manager.add_user(user1)
        print(f"   ✅ 创建用户: {added_user1.username}")
        
        # 创建管理员用户
        admin = User("admin", "admin@example.com", "admin123", "admin")
        added_admin = user_manager.add_user(admin)
        print(f"   ✅ 创建管理员: {added_admin.username}")
        
    except UserAlreadyExistsError as e:
        print(f"   ⚠️ 用户已存在: {e}")
    
    print("\n🔍 2. 用户认证")
    # 测试用户认证
    auth_user = user_manager.authenticate_user("demo_user", "password123")
    if auth_user:
        print(f"   ✅ 用户认证成功: {auth_user.username}")
        print(f"   📅 最后登录时间: {auth_user.last_login}")
    else:
        print("   ❌ 用户认证失败")
    
    print("\n📊 3. 用户统计")
    total_users = user_manager.get_user_count()
    active_users = user_manager.get_active_user_count()
    print(f"   📈 总用户数: {total_users}")
    print(f"   👥 活跃用户数: {active_users}")
    
    print("\n🔎 4. 用户搜索")
    search_results = user_manager.search_users("demo")
    print(f"   🔍 搜索结果: 找到 {len(search_results)} 个用户")
    for user in search_results:
        print(f"      - {user.username} ({user.email})")
    
    print("\n👥 5. 按角色获取用户")
    admin_users = user_manager.get_users_by_role("admin")
    user_users = user_manager.get_users_by_role("user")
    print(f"   👑 管理员用户: {len(admin_users)} 个")
    print(f"   👤 普通用户: {len(user_users)} 个")
    
    print("\n🔄 6. 更新用户信息")
    try:
        updated_user = user_manager.update_user("demo_user", role="moderator")
        print(f"   ✅ 用户角色更新: {updated_user.username} -> {updated_user.role}")
    except UserNotFoundError as e:
        print(f"   ❌ 用户不存在: {e}")
    
    print("\n🗑️ 7. 删除用户")
    try:
        result = user_manager.delete_user("demo_user")
        if result:
            print("   ✅ 用户删除成功")
    except UserNotFoundError as e:
        print(f"   ❌ 用户不存在: {e}")
    
    print("\n📋 8. 最终统计")
    final_count = user_manager.get_user_count()
    print(f"   📊 剩余用户数: {final_count}")
    
    # 清理测试数据
    user_manager.clear_all_users()
    print("\n🧹 清理测试数据完成")
    
    print("\n" + "=" * 50)
    print("🎉 演示完成！")
    print("\n💡 接下来你可以:")
    print("   1. 运行测试: python run_tests.py all")
    print("   2. 查看报告: python run_tests.py serve")
    print("   3. 阅读文档: README.md")
    print("   4. 快速开始: QUICKSTART.md")


if __name__ == "__main__":
    try:
        demo_user_management()
    except Exception as e:
        print(f"❌ 演示过程中发生错误: {e}")
        sys.exit(1)
