# 快速开始指南

## 🚀 5 分钟快速体验

### 步骤 1: 安装依赖

```bash
# 安装Python依赖
pip install -r requirements.txt

# 安装Allure命令行工具 (可选，用于查看报告)
npm install -g allure-commandline
```

### 步骤 2: 运行测试

```bash
# 运行所有测试并生成报告
python run_tests.py all
```

### 步骤 3: 查看报告

```bash
# 启动Allure报告服务器
python run_tests.py serve
```

## 🎯 快速测试命令

### 运行特定类型测试

```bash
# 冒烟测试 (最快)
python run_tests.py smoke

# 单元测试
python run_tests.py unit

# 集成测试
python run_tests.py integration

# API测试
python run_tests.py api

# 参数化测试
python run_tests.py parametrize
```

### 直接使用 pytest

```bash
# 运行所有测试
pytest tests/

# 运行特定文件
pytest tests/test_unit_user.py

# 运行特定标记的测试
pytest -m smoke

# 详细输出
pytest -v

# 生成覆盖率报告
pytest --cov=src --cov-report=html
```

## 📊 查看测试报告

### 1. Allure 报告

```bash
# 生成静态报告
python run_tests.py report

# 启动动态服务器 (推荐)
python run_tests.py serve
```

### 2. HTML 覆盖率报告

运行测试后，打开 `htmlcov/index.html` 查看代码覆盖率。

### 3. pytest 报告

测试结果会直接在控制台显示，包括：

- 测试通过/失败统计
- 失败测试的详细信息
- 执行时间统计

## 🔧 常用配置

### 修改测试标记

在 `pytest.ini` 中添加自定义标记：

```ini
markers =
    smoke: 冒烟测试
    regression: 回归测试
    integration: 集成测试
    unit: 单元测试
    slow: 慢速测试
    api: API测试
    ui: UI测试
    login: 登录相关测试
    user: 用户管理测试
    admin: 管理员功能测试
```

### 修改 Allure 配置

在 `allure.properties` 中配置报告：

```properties
allure.results.directory=allure-results
allure.link.issue.pattern=https://example.com/issue/{}
allure.link.tms.pattern=https://example.com/tms/{}
```

## 🐛 常见问题

### Q: 测试运行失败怎么办？

A: 检查以下几点：

1. Python 版本是否兼容 (需要 3.7+)
2. 所有依赖是否已安装
3. 查看错误信息确定具体问题

### Q: Allure 报告无法生成？

A: 确保：

1. 已安装 allure-commandline
2. allure-results 目录存在
3. 测试已成功运行

### Q: 如何添加新的测试？

A: 在 `tests/` 目录下创建新的测试文件，遵循命名约定：

- 测试文件以 `test_` 开头
- 测试函数以 `test_` 开头
- 测试类以 `Test` 开头

## 📚 学习资源

### pytest 官方文档

- [pytest 官方文档](https://docs.pytest.org/)
- [pytest fixtures](https://docs.pytest.org/en/stable/fixture.html)
- [pytest parametrize](https://docs.pytest.org/en/stable/parametrize.html)

### Allure 官方文档

- [Allure 官方文档](https://docs.qameta.io/allure/)
- [Allure pytest 集成](https://docs.qameta.io/allure/#_pytest)

### 测试最佳实践

- [测试金字塔](https://martinfowler.com/articles/practical-test-pyramid.html)
- [BDD 测试](https://cucumber.io/docs/bdd/)
- [测试驱动开发](https://en.wikipedia.org/wiki/Test-driven_development)

## 🎉 下一步

1. **探索测试用例**: 查看 `tests/` 目录下的各种测试示例
2. **修改测试**: 尝试修改现有测试或添加新的测试用例
3. **自定义报告**: 修改 Allure 配置和测试标记
4. **集成 CI/CD**: 将测试集成到持续集成流水线中

---

**开始你的测试之旅吧！** 🚀
