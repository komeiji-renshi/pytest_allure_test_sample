@echo off
REM Windows批处理脚本 - pytest + allure 测试运行器

echo 🧪 pytest + allure 测试运行器
echo ================================================

REM 检查Python是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python未安装或未添加到PATH
    pause
    exit /b 1
)

REM 检查参数
if "%1"=="" (
    echo 用法: run_tests.bat [命令]
    echo.
    echo 可用命令:
    echo   install     - 安装依赖
    echo   test        - 运行所有测试
    echo   smoke       - 运行冒烟测试
    echo   unit        - 运行单元测试
    echo   integration - 运行集成测试
    echo   api         - 运行API测试
    echo   parametrize - 运行参数化测试
    echo   report      - 生成Allure报告
    echo   serve       - 启动Allure报告服务器
    echo   clean       - 清理测试结果
    echo   all         - 运行完整测试流程
    echo.
    pause
    exit /b 0
)

REM 根据命令执行相应操作
if "%1"=="install" (
    echo 📦 安装项目依赖...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 依赖安装失败
        pause
        exit /b 1
    )
    echo ✅ 依赖安装成功
)

if "%1"=="test" (
    echo 🧪 运行所有测试...
    python -m pytest tests/ -v
    if errorlevel 1 (
        echo ❌ 测试运行失败
        pause
        exit /b 1
    )
    echo ✅ 测试运行成功
)

if "%1"=="smoke" (
    echo 🔥 运行冒烟测试...
    python -m pytest tests/test_smoke.py -v
    if errorlevel 1 (
        echo ❌ 冒烟测试失败
        pause
        exit /b 1
    )
    echo ✅ 冒烟测试成功
)

if "%1"=="unit" (
    echo 🔧 运行单元测试...
    python -m pytest tests/test_unit_*.py -v
    if errorlevel 1 (
        echo ❌ 单元测试失败
        pause
        exit /b 1
    )
    echo ✅ 单元测试成功
)

if "%1"=="integration" (
    echo 🔗 运行集成测试...
    python -m pytest tests/test_integration.py -v
    if errorlevel 1 (
        echo ❌ 集成测试失败
        pause
        exit /b 1
    )
    echo ✅ 集成测试成功
)

if "%1"=="api" (
    echo 🌐 运行API测试...
    python -m pytest tests/test_api.py -v
    if errorlevel 1 (
        echo ❌ API测试失败
        pause
        exit /b 1
    )
    echo ✅ API测试成功
)

if "%1"=="parametrize" (
    echo 📊 运行参数化测试...
    python -m pytest tests/test_parametrize.py -v
    if errorlevel 1 (
        echo ❌ 参数化测试失败
        pause
        exit /b 1
    )
    echo ✅ 参数化测试成功
)

if "%1"=="report" (
    echo 📊 生成Allure报告...
    if not exist "allure-results" (
        echo ❌ allure-results目录不存在，请先运行测试
        pause
        exit /b 1
    )
    allure generate allure-results --clean -o allure-report
    if errorlevel 1 (
        echo ❌ 报告生成失败
        pause
        exit /b 1
    )
    echo ✅ Allure报告已生成
    echo 📊 报告目录: allure-report
    echo 🌐 打开报告: allure-report\index.html
)

if "%1"=="serve" (
    echo 🚀 启动Allure报告服务器...
    if not exist "allure-results" (
        echo ❌ allure-results目录不存在，请先运行测试
        pause
        exit /b 1
    )
    echo 报告将在浏览器中自动打开
    echo 按 Ctrl+C 停止服务器
    allure serve allure-results
)

if "%1"=="clean" (
    echo 🧹 清理测试结果...
    if exist "allure-results" rmdir /s /q "allure-results"
    if exist "allure-report" rmdir /s /q "allure-report"
    if exist "htmlcov" rmdir /s /q "htmlcov"
    if exist "__pycache__" rmdir /s /q "__pycache__"
    if exist "users.json" del "users.json"
    if exist "*.pyc" del "*.pyc"
    echo ✅ 清理完成
)

if "%1"=="all" (
    echo 🚀 运行完整的测试流程...
    echo.
    
    echo 📦 1. 安装依赖...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ 依赖安装失败，停止执行
        pause
        exit /b 1
    )
    
    echo 🧪 2. 运行所有测试...
    python -m pytest tests/ -v
    if errorlevel 1 (
        echo ❌ 测试运行失败
        pause
        exit /b 1
    )
    
    echo 📊 3. 生成Allure报告...
    allure generate allure-results --clean -o allure-report
    if errorlevel 1 (
        echo ❌ 报告生成失败
        pause
        exit /b 1
    )
    
    echo 🚀 4. 启动报告服务器...
    echo 报告将在浏览器中自动打开
    allure serve allure-results
)

echo.
echo ✅ 操作完成!
pause
