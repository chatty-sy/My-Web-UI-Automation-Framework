# 测试标记（Markers）和Allure注解使用指南

本项目使用pytest的标记功能和Allure注解来控制测试的执行并生成详细的测试报告。以下是各种标记和注解的使用方法和配置说明。

## Pytest标记类型

### 1. 内置标记
- `@pytest.mark.smoke` - 冒烟测试标记
- `@pytest.mark.regression` - 回归测试标记
- `@pytest.mark.skip(reason="原因")` - 无条件跳过测试
- `@pytest.mark.skipif(condition, reason="原因")` - 条件满足时跳过测试
- `@pytest.mark.xfail(reason="原因")` - 标记预期会失败的测试

### 2. 配置文件中的标记设置

在 `configs/config.ini` 文件中可以配置标记相关参数：

```ini
[test]
; 测试标记（可选，可设置多个标记，如 'smoke or regression'）
markers = 
; 跳过标记（可选）
skip_markers = 
; 仅运行标记（可选）
run_only_markers = smoke
```

## Allure注解类型

Allure注解用于生成详细的测试报告，提供更好的可视化效果。

### 1. 功能和故事标记
- `@allure.feature("功能名称")` - 标记测试所属的主要功能模块
- `@allure.story("故事名称")` - 标记测试所属的用户故事或场景

### 2. 严重程度标记
- `@allure.severity(allure.severity_level.BLOCKER)` - 阻塞级别
- `@allure.severity(allure.severity_level.CRITICAL)` - 关键级别
- `@allure.severity(allure.severity_level.NORMAL)` - 普通级别
- `@allure.severity(allure.severity_level.MINOR)` - 次要级别
- `@allure.severity(allure.severity_level.TRIVIAL)` - 轻微级别

### 3. 其他注解
- `@allure.title("自定义标题")` - 设置测试用例的标题
- `@allure.description("描述信息")` - 设置测试用例的描述
- `with allure.step("步骤描述")` - 标记测试执行的具体步骤
- `allure.attach()` - 将附件添加到报告中

## WebDriver 配置

测试框架支持多种浏览器配置选项，这些配置在 `configs/config.ini` 文件中定义：

### 1. 浏览器配置
```ini
[browser]
; 浏览器类型，支持 chrome 和 firefox
type = chrome
; 是否启用无头模式（不显示浏览器窗口）
headless = false
; 浏览器窗口大小，宽,高
window_size = 1920,1080
```

### 2. 测试配置（包含超时设置）
```ini
[test]
; 测试的基础URL
base_url = http://localhost:1024/login?redirect=%2Findex
; 超时时间（秒）
timeout = 10
username = admin
password = admin123
; 并行执行的进程数
parallel_processes = 2
; 测试标记（可选，可设置多个标记，如 'smoke or regression'）
markers = 
; 跳过标记（可选）
skip_markers = 
; 仅运行标记（可选）
run_only_markers = smoke
; 测试路径（默认为src/tests/，可指定特定模块路径如src/tests/test_login.py或src/tests/home_page/）
test_path = src/tests/
```

### 3. WebDriver 特性配置
- **浏览器类型**：支持 Chrome、Firefox 等主流浏览器
- **无头模式**：可配置是否显示浏览器窗口，适用于CI/CD环境
- **窗口大小**：可配置浏览器窗口尺寸，确保测试环境一致性
- **超时设置**：隐式等待时间配置，控制元素查找超时
- **并行执行**：支持多进程并行执行测试，提高执行效率
- **驱动管理**：本地优先策略，优先使用项目内驱动文件，失败时自动下载

## 使用方法

### 1. 命令行使用Pytest标记

```bash
# 运行所有标记为smoke的测试
python run_from_config.py --run-only "smoke"

# 运行标记为smoke或regression的测试
python run_from_config.py --run-only "smoke or regression"

# 运行标记为smoke但排除标记为slow的测试
python run_from_config.py --run-only "smoke and not slow"

# 跳过标记为slow的测试
python run_from_config.py --skip-markers "slow"

# 使用-m参数（传统方式）
python run_from_config.py -m "smoke"
```

### 2. 通过配置文件设置

修改 `configs/config.ini` 文件中的相应参数：

- 要仅运行冒烟测试，设置 `run_only_markers = smoke`
- 要跳过特定标记的测试，设置 `skip_markers = slow`
- 要运行特定标记的测试，设置 `markers = smoke`

### 3. 代码中使用标记和Allure注解

在测试文件中使用标记装饰器和Allure注解：

```python
import pytest
import allure

@allure.feature("登录模块")
class TestLogin:

    @allure.story("用户登录成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("测试用户成功登录")
    @allure.description("验证用户使用正确凭据可以成功登录系统")
    @pytest.mark.smoke
    def test_successful_login(self, driver):
        with allure.step("打开登录页面"):
            # 执行打开登录页面操作
            pass
        
        with allure.step("输入用户名和密码"):
            # 执行输入凭据操作
            pass
        
        with allure.step("点击登录按钮"):
            # 执行登录操作
            pass
        
        # 添加附件到报告
        allure.attach("预期结果: 用户成功登录", 
                     name="预期结果", 
                     attachment_type=allure.attachment_type.TEXT)
    
    @allure.story("用户登录失败")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.regression
    def test_failed_login(self, driver):
        with allure.step("尝试使用错误凭据登录"):
            # 执行错误凭据登录操作
            pass
```

### 4. Allure步骤和附件

使用Allure步骤来记录测试执行过程：

```python
import allure

def test_example():
    with allure.step("执行步骤1"):
        # 执行操作
        pass
    
    with allure.step("执行步骤2"):
        # 执行更多操作
        pass
    
    # 添加附件到报告
    allure.attach("附加信息", 
                 name="文本附件", 
                 attachment_type=allure.attachment_type.TEXT)
    
    # 添加截图附件
    # allure.attach.file("path/to/screenshot.png", 
    #                   name="截图附件", 
    #                   attachment_type=allure.attachment_type.PNG)
```

## 自动生成截图功能

框架已集成自动截图功能，当测试失败时会自动截图并附加到Allure报告中：

1. 截图会在测试失败时自动执行
2. 截图文件保存在 `screenshots/` 目录下
3. 截图会自动附加到Allure报告中
4. 截图会显示在测试失败的步骤中

此功能通过 `conftest.py` 中的 `pytest_runtest_makereport` 钩子实现。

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

## 常用标记组合

- `--run-only "smoke"` - 仅运行冒烟测试
- `--run-only "smoke or regression"` - 运行冒烟或回归测试
- `--run-only "not slow"` - 运行除slow标记外的所有测试
- `--skip-markers "slow"` - 跳过标记为slow的测试

## 优先级

命令行参数的优先级高于配置文件中的设置：
1. 命令行 `--run-only` 参数（最高优先级）
2. 命令行 `--skip-markers` 参数
3. 命令行 `-m` 参数
4. 配置文件中的 `run_only_markers`
5. 配置文件中的 `skip_markers`
6. 配置文件中的 `markers`