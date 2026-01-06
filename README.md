# Web UI 自动化测试框架

这是一个基于 Selenium 和 Pytest 的 Web UI 自动化测试框架。

## 项目结构

```
My-Web-UI-Automation-Framework/
├── configs/                 # 配置文件
├── src/
│   ├── common/             # 公共组件
│   │   ├── config.py       # 配置管理
│   │   ├── logger.py       # 日志管理
│   │   ├── test_data.py    # 测试数据管理
│   │   ├── utils.py        # 工具函数
│   │   └── webdriver_manager.py # WebDriver管理
│   ├── page_objects/       # 页面对象
│   └── tests/              # 测试用例
├── test_datas/             # 测试数据
├── webdriver/              # WebDriver二进制文件
├── allure-results/         # Allure结果
├── allure-report/          # Allure报告
├── run.py                  # 测试运行入口
└── requirements.txt        # 依赖管理
```

## 环境配置

1. 安装 Python 3.8+
2. 安装依赖：`pip install -r requirements.txt`
3. 配置浏览器驱动（或使用自动下载）

## 运行测试

```bash
# 运行所有测试
python run.py

# 生成HTML报告
python run.py --html

# 生成Allure报告
python run.py --allure

# 运行指定测试路径
python run.py src/tests/test_login.py

# 运行带标记的测试
python run.py -m "smoke"
```

## 特性

- Page Object 模式
- 配置化管理
- 多种报告格式支持
- 自动化截图
- 跨浏览器支持
- 测试数据驱动