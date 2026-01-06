# Allure测试报告使用指南

## 概述
本项目支持生成Allure测试报告，Allure是一个灵活的、轻量级的测试报告工具，可以提供详细的测试执行信息。

## 安装依赖

### 1. 安装Allure命令行工具
```bash
# macOS
brew install allure

# Windows (使用Chocolatey)
choco install allure

# Linux (Ubuntu/Debian)
sudo apt-get install allure
```

### 2. 安装Python依赖
```bash
pip install allure-pytest
```

## 生成Allure报告

### 方法1: 使用run.py脚本（推荐）
```bash
# 生成静态Allure报告
python run.py --allure src/tests/

# 生成Allure报告并启动本地服务器
python run.py --allure-serve src/tests/

# 生成Allure报告和HTML报告
python run.py --allure --html src/tests/

# 执行特定测试并生成Allure报告
python run.py --allure src/tests/test_login.py
```

### 方法2: 直接使用pytest命令
```bash
# 生成Allure结果数据
pytest src/tests/ --alluredir=./allure-results

# 生成并查看报告
allure serve allure-results

# 或生成静态报告
allure generate allure-results -o allure-report --clean
```

## Allure注解使用

在测试代码中可以使用以下Allure注解来丰富报告内容：

```python
import allure

@allure.feature("功能名称")
@allure.story("故事名称")
@allure.title("测试用例标题")
@allure.description("测试用例详细描述")
@allure.severity(allure.severity_level.CRITICAL)
def test_example():
    with allure.step("执行步骤1"):
        # 执行操作
        pass
    
    # 添加附件
    allure.attach("附加信息", name="文本附件", attachment_type=allure.attachment_type.TEXT)
```

## 自动截图功能

框架已集成自动截图功能，当测试失败时会自动截图并附加到Allure报告中：

1. 截图会在测试失败时自动执行
2. 截图文件保存在 `src/tests/screenshots/` 目录下
3. 截图会自动附加到Allure报告中
4. 截图会显示在测试失败的步骤中

此功能通过 `conftest.py` 中的 `pytest_runtest_makereport` 钩子实现。

## 报告查看

1. **静态报告**: 生成在 `allure-report/` 目录下，直接在浏览器中打开 `index.html` 文件
2. **动态服务**: 使用 `--allure-serve` 参数，报告将在 `http://localhost:62818` 上启动

## 常见问题

### 1. Allure命令未找到
- 确保已安装Allure命令行工具
- 检查环境变量是否配置正确

### 2. 生成报告失败
- 确保已安装 `allure-pytest` 包
- 确保测试执行成功生成了 `allure-results` 目录

### 3. 报告中缺少信息
- 检查测试代码中是否使用了Allure注解
- 确保测试执行时没有中断

## 配置文件

项目中的 [configs/config.ini](configs/config.ini) 包含Allure相关配置：
```ini
[report]
; 是否生成allure报告
generate_allure = true
; allure报告数据目录
allure_report_dir = reports/allure
```

## 最佳实践

1. 在测试类和方法上使用适当的Allure注解
2. 为失败的测试添加截图和日志
3. 定期清理旧的Allure结果文件
4. 在CI/CD流程中集成Allure报告生成