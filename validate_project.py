#!/usr/bin/env python3
"""
项目验证脚本
检查项目结构和文件完整性
"""
import os
import sys
from pathlib import Path


def check_file_exists(file_path, description):
    """检查文件是否存在"""
    if os.path.exists(file_path):
        print(f"✅ {description}: {file_path}")
        return True
    else:
        print(f"❌ {description}: {file_path} (缺失)")
        return False


def check_directory_exists(dir_path, description):
    """检查目录是否存在"""
    if os.path.isdir(dir_path):
        print(f"✅ {description}: {dir_path}")
        return True
    else:
        print(f"❌ {description}: {dir_path} (缺失)")
        return False


def validate_project():
    """验证项目完整性"""
    print("🔍 验证项目完整性")
    print("=" * 50)
    
    required_files = [
        ("requirements.txt", "项目依赖文件"),
        ("pytest.ini", "pytest配置文件"),
        ("allure.properties", "allure配置文件"),
        ("conftest.py", "全局测试配置"),
        ("README.md", "项目说明文档"),
        ("LICENSE", "许可证文件"),
        ("run_tests.py", "Python测试运行脚本"),
        ("run_tests.bat", "Windows批处理脚本"),
        ("run_tests.sh", "Linux/Mac shell脚本"),
        ("demo.py", "演示脚本"),
        (".gitignore", "Git忽略文件"),
    ]
    
    required_dirs = [
        ("src", "源代码目录"),
        ("tests", "测试代码目录"),
    ]
    
    required_src_files = [
        ("src/__init__.py", "源代码包初始化文件"),
        ("src/user.py", "用户数据模型"),
        ("src/user_management.py", "用户管理核心逻辑"),
        ("src/api_client.py", "API客户端模拟"),
        ("src/exceptions.py", "自定义异常类"),
    ]
    
    required_test_files = [
        ("tests/__init__.py", "测试包初始化文件"),
        ("tests/conftest.py", "测试配置和fixture"),
        ("tests/test_unit_user.py", "用户模型单元测试"),
        ("tests/test_unit_user_management.py", "用户管理单元测试"),
        ("tests/test_integration.py", "集成测试"),
        ("tests/test_api.py", "API测试"),
        ("tests/test_smoke.py", "冒烟测试"),
        ("tests/test_parametrize.py", "参数化测试"),
    ]
    
    print("\n📁 检查根目录文件:")
    root_files_ok = all(check_file_exists(file, desc) for file, desc in required_files)
    
    print("\n📂 检查目录结构:")
    dirs_ok = all(check_directory_exists(dir, desc) for dir, desc in required_dirs)
    
    print("\n📄 检查源代码文件:")
    src_files_ok = all(check_file_exists(file, desc) for file, desc in required_src_files)
    
    print("\n🧪 检查测试文件:")
    test_files_ok = all(check_file_exists(file, desc) for file, desc in required_test_files)
    
    print("\n" + "=" * 50)
    
    if all([root_files_ok, dirs_ok, src_files_ok, test_files_ok]):
        print("🎉 项目验证通过！所有必需文件都存在。")
        return True
    else:
        print("❌ 项目验证失败！存在缺失的文件。")
        return False


def check_python_imports():
    """检查Python导入是否正常"""
    print("\n🐍 检查Python导入:")
    print("-" * 30)
    
    try:
        # 添加src目录到Python路径
        sys.path.insert(0, 'src')
        
        # 检查源代码导入
        from src.user import User
        print("✅ 用户模型导入成功")
        
        from src.user_management import UserManager
        print("✅ 用户管理器导入成功")
        
        from src.api_client import APIClient
        print("✅ API客户端导入成功")
        
        from src.exceptions import UserNotFoundError
        print("✅ 异常类导入成功")
        
        # 测试基本功能
        user_manager = UserManager()
        print("✅ 用户管理器实例化成功")
        
        return True
        
    except ImportError as e:
        print(f"❌ 导入失败: {e}")
        return False
    except Exception as e:
        print(f"❌ 其他错误: {e}")
        return False


def main():
    """主函数"""
    print("🧪 pytest + allure 项目验证")
    print("=" * 50)
    
    # 验证项目结构
    structure_ok = validate_project()
    
    # 检查Python导入
    imports_ok = check_python_imports()
    
    print("\n" + "=" * 50)
    print("📊 验证结果:")
    print(f"   项目结构: {'✅ 通过' if structure_ok else '❌ 失败'}")
    print(f"   Python导入: {'✅ 通过' if imports_ok else '❌ 失败'}")
    
    if structure_ok and imports_ok:
        print("\n🎉 项目验证完全通过！")
        print("\n💡 接下来你可以:")
        print("   1. 运行演示: python demo.py")
        print("   2. 运行测试: python run_tests.py all")
        print("   3. 查看文档: README.md")
        return 0
    else:
        print("\n❌ 项目验证失败，请检查缺失的文件。")
        return 1


if __name__ == "__main__":
    sys.exit(main())
