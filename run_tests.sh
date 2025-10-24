#!/bin/bash
# Linux/Mac shell脚本 - pytest + allure 测试运行器

echo "🧪 pytest + allure 测试运行器"
echo "================================================"

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3未安装"
    exit 1
fi

# 检查参数
if [ $# -eq 0 ]; then
    echo "用法: $0 [命令]"
    echo ""
    echo "可用命令:"
    echo "  install     - 安装依赖"
    echo "  test        - 运行所有测试"
    echo "  smoke       - 运行冒烟测试"
    echo "  unit        - 运行单元测试"
    echo "  integration - 运行集成测试"
    echo "  api         - 运行API测试"
    echo "  parametrize - 运行参数化测试"
    echo "  report      - 生成Allure报告"
    echo "  serve       - 启动Allure报告服务器"
    echo "  clean       - 清理测试结果"
    echo "  all         - 运行完整测试流程"
    echo ""
    exit 0
fi

# 根据命令执行相应操作
case "$1" in
    "install")
        echo "📦 安装项目依赖..."
        pip3 install -r requirements.txt
        if [ $? -ne 0 ]; then
            echo "❌ 依赖安装失败"
            exit 1
        fi
        echo "✅ 依赖安装成功"
        ;;
    
    "test")
        echo "🧪 运行所有测试..."
        python3 -m pytest tests/ -v
        if [ $? -ne 0 ]; then
            echo "❌ 测试运行失败"
            exit 1
        fi
        echo "✅ 测试运行成功"
        ;;
    
    "smoke")
        echo "🔥 运行冒烟测试..."
        python3 -m pytest tests/test_smoke.py -v
        if [ $? -ne 0 ]; then
            echo "❌ 冒烟测试失败"
            exit 1
        fi
        echo "✅ 冒烟测试成功"
        ;;
    
    "unit")
        echo "🔧 运行单元测试..."
        python3 -m pytest tests/test_unit_*.py -v
        if [ $? -ne 0 ]; then
            echo "❌ 单元测试失败"
            exit 1
        fi
        echo "✅ 单元测试成功"
        ;;
    
    "integration")
        echo "🔗 运行集成测试..."
        python3 -m pytest tests/test_integration.py -v
        if [ $? -ne 0 ]; then
            echo "❌ 集成测试失败"
            exit 1
        fi
        echo "✅ 集成测试成功"
        ;;
    
    "api")
        echo "🌐 运行API测试..."
        python3 -m pytest tests/test_api.py -v
        if [ $? -ne 0 ]; then
            echo "❌ API测试失败"
            exit 1
        fi
        echo "✅ API测试成功"
        ;;
    
    "parametrize")
        echo "📊 运行参数化测试..."
        python3 -m pytest tests/test_parametrize.py -v
        if [ $? -ne 0 ]; then
            echo "❌ 参数化测试失败"
            exit 1
        fi
        echo "✅ 参数化测试成功"
        ;;
    
    "report")
        echo "📊 生成Allure报告..."
        if [ ! -d "allure-results" ]; then
            echo "❌ allure-results目录不存在，请先运行测试"
            exit 1
        fi
        allure generate allure-results --clean -o allure-report
        if [ $? -ne 0 ]; then
            echo "❌ 报告生成失败"
            exit 1
        fi
        echo "✅ Allure报告已生成"
        echo "📊 报告目录: allure-report"
        echo "🌐 打开报告: allure-report/index.html"
        ;;
    
    "serve")
        echo "🚀 启动Allure报告服务器..."
        if [ ! -d "allure-results" ]; then
            echo "❌ allure-results目录不存在，请先运行测试"
            exit 1
        fi
        echo "报告将在浏览器中自动打开"
        echo "按 Ctrl+C 停止服务器"
        allure serve allure-results
        ;;
    
    "clean")
        echo "🧹 清理测试结果..."
        rm -rf allure-results allure-report htmlcov __pycache__ users.json *.pyc
        echo "✅ 清理完成"
        ;;
    
    "all")
        echo "🚀 运行完整的测试流程..."
        echo ""
        
        echo "📦 1. 安装依赖..."
        pip3 install -r requirements.txt
        if [ $? -ne 0 ]; then
            echo "❌ 依赖安装失败，停止执行"
            exit 1
        fi
        
        echo "🧪 2. 运行所有测试..."
        python3 -m pytest tests/ -v
        if [ $? -ne 0 ]; then
            echo "❌ 测试运行失败"
            exit 1
        fi
        
        echo "📊 3. 生成Allure报告..."
        allure generate allure-results --clean -o allure-report
        if [ $? -ne 0 ]; then
            echo "❌ 报告生成失败"
            exit 1
        fi
        
        echo "🚀 4. 启动报告服务器..."
        echo "报告将在浏览器中自动打开"
        allure serve allure-results
        ;;
    
    *)
        echo "❌ 未知命令: $1"
        echo "使用 '$0' 查看可用命令"
        exit 1
        ;;
esac

echo ""
echo "✅ 操作完成!"
