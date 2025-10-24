#!/usr/bin/env python3
"""
带日志记录的测试运行脚本
"""
import os
import sys
import subprocess
import argparse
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


def install_dependencies(session_logger=None):
    """安装依赖"""
    print("安装项目依赖...")
    command = "pip install -r requirements.txt"
    return run_command(command, "安装依赖包", session_logger)


def run_tests(session_logger=None):
    """运行测试"""
    print("运行所有测试...")
    command = "python -m pytest tests/"
    return run_command(command, "运行所有测试", session_logger)


def generate_report(session_logger=None):
    """生成报告"""
    print("生成Allure报告...")
    
    # 检查allure命令是否可用
    try:
        subprocess.run("allure --version", shell=True, check=True, capture_output=True)
        command = "allure generate allure-results -o allure-report --clean"
        return run_command(command, "生成Allure报告", session_logger)
    except subprocess.CalledProcessError:
        print("⚠️  Allure命令不可用，跳过报告生成")
        if session_logger:
            session_logger.warning("Allure命令不可用，跳过报告生成")
        return True


def main():
    """主函数"""
    parser = argparse.ArgumentParser(description="pytest + allure 测试运行器 (带日志记录)")
    parser.add_argument("command", nargs="?", default="all", 
                       help="要执行的命令 (all, test, report, install)")
    
    args = parser.parse_args()
    
    # 创建会话日志器
    session_name = datetime.now().strftime("%Y%m%d_%H%M%S")
    session_logger = get_session_logger(session_name)
    
    print("🧪 pytest + allure 测试运行器 (带日志记录)")
    print("="*50)
    print(f"📝 会话日志文件: log/session_{session_name}.log")
    print("="*50)
    
    session_logger.info("开始测试运行器")
    session_logger.info(f"命令参数: {args}")
    
    success = True
    
    if args.command in ["all", "install"]:
        if not install_dependencies(session_logger):
            print("❌ 依赖安装失败")
            session_logger.error("依赖安装失败")
            success = False
    
    if args.command in ["all", "test"] and success:
        if not run_tests(session_logger):
            print("❌ 测试运行失败")
            session_logger.error("测试运行失败")
            success = False
    
    if args.command in ["all", "report"] and success:
        if not generate_report(session_logger):
            print("❌ 报告生成失败")
            session_logger.error("报告生成失败")
            success = False
    
    if success:
        print("\n🎉 所有操作完成!")
        session_logger.info("所有操作完成")
    else:
        print("\n❌ 操作失败，请检查错误信息")
        session_logger.error("操作失败")
        sys.exit(1)


if __name__ == "__main__":
    main()
