# pytest + allure 演示项目

这是一个完整的 pytest + allure 测试框架演示项目，展示如何使用 pytest 进行各种类型的测试，并使用 allure 生成美观的测试报告。

## 📋 项目概述

本项目实现了一个简单的用户管理系统，并围绕该系统创建了全面的测试用例，演示了 pytest 和 allure 的各种功能特性。

### 🎯 项目目标

- 演示 pytest 的各种测试功能和最佳实践
- 展示 allure 报告系统的强大功能
- 提供一个完整的测试框架参考实现
- 涵盖单元测试、集成测试、API 测试等多种测试类型

## 🏗️ 项目结构

```
pytest_allure_test/
├── src/                          # 源代码目录
│   ├── __init__.py
│   ├── user.py                   # 用户数据模型
│   ├── user_management.py        # 用户管理核心逻辑
│   ├── api_client.py             # API客户端模拟
│   └── exceptions.py             # 自定义异常类
├── tests/                        # 测试目录
│   ├── __init__.py
│   ├── conftest.py               # 测试配置和fixture
│   ├── test_unit_user.py         # 用户模型单元测试
│   ├── test_unit_user_management.py  # 用户管理单元测试
│   ├── test_integration.py       # 集成测试
│   ├── test_api.py               # API测试
│   ├── test_smoke.py             # 冒烟测试
│   └── test_parametrize.py       # 参数化测试
├── requirements.txt              # 项目依赖
├── pytest.ini                   # pytest配置文件
├── allure.properties             # allure配置文件
├── conftest.py                   # 全局测试配置
├── run_tests.py                  # Python测试运行脚本
├── run_tests.bat                 # Windows批处理脚本
├── run_tests.sh                  # Linux/Mac shell脚本
└── README.md                     # 项目说明文档
```

## 🚀 快速开始

### 环境要求

- Python 3.7+
- pip

### 安装步骤

1. **克隆项目**

   ```bash
   git clone <repository-url>
   cd pytest_allure_test
   ```

2. **安装依赖**

   ```bash
   pip install -r requirements.txt
   ```

3. **运行测试**

   ```bash
   # 运行所有测试
   python run_tests.py all

   # 或者使用批处理脚本 (Windows)
   run_tests.bat all

   # 或者使用shell脚本 (Linux/Mac)
   ./run_tests.sh all
   ```

## 🧪 测试类型说明

### 1. 单元测试 (Unit Tests)

**文件**: `tests/test_unit_*.py`

- **test_unit_user.py**: 测试用户模型的基本功能

  - 用户创建和属性验证
  - 密码哈希和验证
  - 用户数据转换
  - 边界条件测试

- **test_unit_user_management.py**: 测试用户管理核心逻辑
  - 用户 CRUD 操作
  - 用户认证
  - 用户搜索和过滤
  - 数据持久化

### 2. 集成测试 (Integration Tests)

**文件**: `tests/test_integration.py`

- 完整的用户生命周期测试
- 多用户管理场景
- 数据持久化和恢复
- 错误处理和恢复
- 系统性能测试

### 3. API 测试 (API Tests)

**文件**: `tests/test_api.py`

- API 客户端功能测试
- HTTP 请求模拟
- 错误处理和异常情况
- 完整的 API 工作流程

### 4. 冒烟测试 (Smoke Tests)

**文件**: `tests/test_smoke.py`

- 核心功能快速验证
- 系统基本状态检查
- 数据完整性验证
- 基本性能验证

### 5. 参数化测试 (Parametrized Tests)

**文件**: `tests/test_parametrize.py`

- 使用`@pytest.mark.parametrize`装饰器
- 多参数组合测试
- 边界条件批量测试
- 性能测试参数化

## 🎨 pytest 功能演示

### 1. Fixture 使用

```python
@pytest.fixture(scope="function")
def user_manager():
    """用户管理器fixture"""
    manager = UserManager()
    yield manager
    manager.clear_all_users()  # 清理测试数据
```

### 2. 参数化测试

```python
@pytest.mark.parametrize("username,email,password,role,expected_role", [
    ("user1", "user1@example.com", "password123", "user", "user"),
    ("admin1", "admin1@example.com", "admin123", "admin", "admin"),
])
def test_create_users_with_different_roles(username, email, password, role, expected_role):
    # 测试逻辑
```

### 3. 标记和过滤

```python
@pytest.mark.smoke
@pytest.mark.login
def test_user_login():
    # 冒烟测试 - 登录功能
```

### 4. 异常测试

```python
def test_user_not_found():
    with pytest.raises(UserNotFoundError):
        user_manager.get_user("nonexistent_user")
```

### 5. 模拟和 Mock

```python
def test_api_with_mock(mock_api_response):
    mock_api_response.get(
        "http://localhost:8000/api/users",
        json={"users": []},
        status_code=200
    )
    # 测试逻辑
```

## 📊 Allure 报告功能

### 1. 测试分类和标签

```python
@allure.feature("用户管理")
@allure.story("用户创建")
@allure.title("测试创建有效用户")
@allure.severity(allure.severity_level.CRITICAL)
def test_create_user():
    # 测试逻辑
```

### 2. 测试步骤

```python
def test_user_lifecycle():
    with allure.step("创建用户"):
        user = create_user()

    with allure.step("认证用户"):
        auth_user = authenticate_user(user)

    with allure.step("验证结果"):
        assert auth_user is not None
```

### 3. 附件和截图

```python
def test_with_attachment():
    result = perform_test()
    allure.attach(
        str(result),
        name="测试结果",
        attachment_type=allure.attachment_type.TEXT
    )
```

### 4. 环境信息

```python
def pytest_configure(config):
    allure.dynamic.environment(
        Python版本=sys.version,
        pytest版本=pytest.__version__,
        操作系统=os.name
    )
```

## 🛠️ 运行测试

### 使用 Python 脚本

```bash
# 运行所有测试
python run_tests.py all

# 运行特定类型测试
python run_tests.py smoke
python run_tests.py unit
python run_tests.py integration
python run_tests.py api

# 生成报告
python run_tests.py report

# 启动报告服务器
python run_tests.py serve
```

### 使用批处理脚本 (Windows)

```cmd
# 运行所有测试
run_tests.bat all

# 运行冒烟测试
run_tests.bat smoke

# 生成报告
run_tests.bat report
```

### 使用 Shell 脚本 (Linux/Mac)

```bash
# 运行所有测试
./run_tests.sh all

# 运行单元测试
./run_tests.sh unit

# 启动报告服务器
./run_tests.sh serve
```

### 直接使用 pytest 命令

```bash
# 运行所有测试
pytest tests/

# 运行特定标记的测试
pytest -m smoke
pytest -m "smoke and login"

# 运行特定文件
pytest tests/test_unit_user.py

# 生成覆盖率报告
pytest --cov=src --cov-report=html

# 生成allure报告
pytest --alluredir=allure-results
allure generate allure-results --clean -o allure-report
```

## 📈 测试报告

### 1. HTML 覆盖率报告

运行测试后，在`htmlcov/index.html`中查看代码覆盖率报告。

### 2. Allure 测试报告

1. **生成报告**:

   ```bash
   allure generate allure-results --clean -o allure-report
   ```

2. **查看报告**:
   - 静态报告: 打开`allure-report/index.html`
   - 动态服务器: `allure serve allure-results`

### 3. 报告功能

- **测试概览**: 总体测试结果统计
- **测试分类**: 按功能模块分类展示
- **失败分析**: 详细的失败原因和堆栈信息
- **历史趋势**: 测试结果历史对比
- **环境信息**: 测试环境配置信息

## 🔧 配置说明

### pytest.ini 配置

```ini
[tool:pytest]
testpaths = tests
addopts =
    --strict-markers
    --verbose
    --cov=src
    --alluredir=allure-results

markers =
    smoke: 冒烟测试
    regression: 回归测试
    integration: 集成测试
```

### allure.properties 配置

```properties
allure.results.directory=allure-results
allure.link.issue.pattern=https://example.com/issue/{}
allure.link.tms.pattern=https://example.com/tms/{}
```

## 📚 最佳实践

### 1. 测试组织

- 按功能模块组织测试文件
- 使用清晰的命名约定
- 合理使用 fixture 进行数据准备

### 2. 测试数据管理

- 使用 fixture 管理测试数据
- 测试后自动清理数据
- 使用参数化减少重复代码

### 3. 报告优化

- 使用 allure 标签分类测试
- 添加详细的测试步骤
- 包含必要的附件和截图

### 4. 持续集成

- 配置 CI/CD 流水线
- 自动化测试执行
- 集成测试报告生成

## 🐛 故障排除

### 常见问题

1. **依赖安装失败**

   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

2. **allure 命令不存在**

   ```bash
   # 安装allure命令行工具
   npm install -g allure-commandline
   ```

3. **测试运行失败**
   - 检查 Python 版本兼容性
   - 确认所有依赖已正确安装
   - 查看错误日志获取详细信息

## 🤝 贡献指南

1. Fork 项目
2. 创建功能分支
3. 提交更改
4. 推送到分支
5. 创建 Pull Request

## 📄 许可证

本项目采用 MIT 许可证 - 查看[LICENSE](LICENSE)文件了解详情。

## 📞 联系方式

如有问题或建议，请通过以下方式联系：

- 创建 Issue
- 发送邮件
- 提交 Pull Request

---

**享受测试的乐趣！** 🎉
