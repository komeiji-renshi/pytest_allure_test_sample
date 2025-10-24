#!/usr/bin/env python3
"""
测试运行脚本
"""
import os
import sys
import subprocess
import argparse
from pathlib import Path
from datetime import datetime

# 添加src目录到Python路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.logger import get_session_logger


def run_command(command, description, session_logger=None):
    """运行命令并打印结果"""
    print(f"\n{'='*50}")
    print(f"执行: {description}")
    print(f"命令: {command}")
    print(f"{'='*50}")
    
    # 记录到日志
    if session_logger:
        session_logger.info(f"执行: {description}")
        session_logger.info(f"命令: {command}")
    
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print("✅ 执行成功")
        if result.stdout:
            print("响应:")
            print(result.stdout)
            if session_logger:
                session_logger.info(f"执行成功 - 输出: {result.stdout}")
        return True
    except subprocess.CalledProcessError as e:
        print("❌ 执行失败")
        print(f"错误代码: {e.returncode}")
        if e.stdout:
            print("标准输出:")
            print(e.stdout)
        if e.stderr:
            print("错误输出:")
            print(e.stderr)
        
        if session_logger:
            session_logger.error(f"执行失败 - 错误代码: {e.returncode}")
            if e.stdout:
                session_logger.error(f"标准输出: {e.stdout}")
            if e.stderr:
                session_logger.error(f"错误输出: {e.stderr}")
        
        return False


def install_dependencies():
    """安装依赖"""
    print("安装项目依赖...")
    return run_command("pip install -r requirements.txt", "安装依赖包")


def run_tests(test_type="all", verbose=False):
    """运行测试"""
    base_cmd = "python -m pytest"
    
    if verbose:
        base_cmd += " -v"
    
    if test_type == "smoke":
        cmd = f"{base_cmd} -m smoke tests/"
        description = "运行冒烟测试"
    elif test_type == "unit":
        cmd = f"{base_cmd} tests/test_unit_*.py"
        description = "运行单元测试"
    elif test_type == "integration":
        cmd = f"{base_cmd} tests/test_integration.py"
        description = "运行集成测试"
    elif test_type == "api":
        cmd = f"{base_cmd} tests/test_api.py"
        description = "运行API测试"
    elif test_type == "parametrize":
        cmd = f"{base_cmd} tests/test_parametrize.py"
        description = "运行参数化测试"
    else:
        cmd = f"{base_cmd} tests/"
        description = "运行所有测试"
    
    return run_command(cmd, description)


def generate_allure_report():
    """生成Allure报告"""
    # 检查allure-results目录是否存在
    if not os.path.exists("allure-results"):
        print("❌ allure-results目录不存在，请先运行测试")
        return False
    
    # 生成Allure报告
    cmd = "allure generate allure-results --clean -o allure-report"
    success = run_command(cmd, "生成Allure报告")
    
    if success:
        print("\n📊 Allure报告已生成:")
        print("   - 报告目录: allure-report")
        print("   - 查看报告: allure serve allure-results")
        print("   - 或者打开: allure-report/index.html")
    
    return success


def serve_allure_report():
    """启动Allure报告服务器"""
    if not os.path.exists("allure-results"):
        print("❌ allure-results目录不存在，请先运行测试")
        return False
    
    print("🚀 启动Allure报告服务器...")
    print("报告将在浏览器中自动打开")
    print("按 Ctrl+C 停止服务器")
    
    try:
        subprocess.run(["allure", "serve", "allure-results"], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ 启动服务器失败: {e}")
        return False
    except KeyboardInterrupt:
        print("\n🛑 服务器已停止")
        return True


def clean_results():
    """清理测试结果"""
    import shutil
    
    dirs_to_clean = ["allure-results", "allure-report", "htmlcov", "__pycache__"]
    files_to_clean = ["users.json", "*.pyc"]
    
    print("🧹 清理测试结果...")
    
    for dir_name in dirs_to_clean:
        if os.path.exists(dir_name):
            shutil.rmtree(dir_name)
            print(f"   - 删除目录: {dir_name}")
    
    for file_pattern in files_to_clean:
        import glob
        for file_path in glob.glob(file_pattern):
            os.remove(file_path)
            print(f"   - 删除文件: {file_path}")
    
    print("✅ 清理完成")


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="pytest + allure 测试运行器")
    parser.add_argument("command", choices=[
        "install", "test", "smoke", "unit", "integration", "api", "parametrize",
        "report", "serve", "clean", "all"
    ], help="要执行的命令")
    parser.add_argument("-v", "--verbose", action="store_true", help="详细输出")
    parser.add_argument("-t", "--test-type", choices=[
        "all", "smoke", "unit", "integration", "api", "parametrize"
    ], default="all", help="测试类型")
    
    args = parser.parse_args()
    
    print("🧪 pytest + allure 测试运行器")
    print("=" * 50)
    
    success = True
    
    if args.command == "install":
        success = install_dependencies()
    
    elif args.command == "test":
        success = run_tests(args.test_type, args.verbose)
    
    elif args.command in ["smoke", "unit", "integration", "api", "parametrize"]:
        success = run_tests(args.command, args.verbose)
    
    elif args.command == "report":
        success = generate_allure_report()
    
    elif args.command == "serve":
        success = serve_allure_report()
    
    elif args.command == "clean":
        clean_results()
    
    elif args.command == "all":
        print("🚀 运行完整的测试流程...")
        
        # 1. 安装依赖
        if not install_dependencies():
            print("❌ 依赖安装失败，停止执行")
            return
        
        # 2. 运行测试
        if not run_tests("all", args.verbose):
            print("❌ 测试运行失败")
            success = False
        
        # 3. 生成报告
        if not generate_allure_report():
            print("❌ 报告生成失败")
            success = False
        
        # 4. 启动报告服务器
        if success:
            serve_allure_report()
    
    if success:
        print("\n✅ 所有操作完成成功!")
    else:
        print("\n❌ 操作失败，请检查错误信息")
        sys.exit(1)


if __name__ == "__main__":
    main()
