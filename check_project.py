#!/usr/bin/env python3
"""
项目检查脚本 - 简化版本
"""
import os
import sys

def check_project():
    """检查项目完整性"""
    print("Checking project structure...")
    print("=" * 50)
    
    # 检查关键文件
    files_to_check = [
        "requirements.txt",
        "pytest.ini", 
        "README.md",
        "run_tests.py",
        "demo.py"
    ]
    
    # 检查目录
    dirs_to_check = [
        "src",
        "tests"
    ]
    
    print("\nChecking files:")
    for file in files_to_check:
        if os.path.exists(file):
            print(f"OK: {file}")
        else:
            print(f"Missing: {file}")
    
    print("\nChecking directories:")
    for dir in dirs_to_check:
        if os.path.isdir(dir):
            print(f"OK: {dir}/")
        else:
            print(f"Missing: {dir}/")
    
    # 检查源代码文件
    src_files = [
        "src/__init__.py",
        "src/user.py",
        "src/user_management.py",
        "src/api_client.py",
        "src/exceptions.py"
    ]
    
    print("\nChecking source files:")
    for file in src_files:
        if os.path.exists(file):
            print(f"OK: {file}")
        else:
            print(f"Missing: {file}")
    
    # 检查测试文件
    test_files = [
        "tests/__init__.py",
        "tests/conftest.py",
        "tests/test_unit_user.py",
        "tests/test_unit_user_management.py",
        "tests/test_integration.py",
        "tests/test_api.py",
        "tests/test_smoke.py",
        "tests/test_parametrize.py"
    ]
    
    print("\nChecking test files:")
    for file in test_files:
        if os.path.exists(file):
            print(f"OK: {file}")
        else:
            print(f"Missing: {file}")
    
    print("\n" + "=" * 50)
    print("Project check completed!")

if __name__ == "__main__":
    check_project()
