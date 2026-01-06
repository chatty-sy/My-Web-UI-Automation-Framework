# WebDriver 设置说明

## ChromeDriver 手动下载指南

由于网络访问限制，您可能需要手动下载ChromeDriver。

### 1. 检查Chrome浏览器版本
比如Chrome版本是：143.0.7499.170

### 2. 下载ChromeDriver
1. 访问国内镜像站点：
   - https://registry.npmmirror.com/-/binary/chromedriver/
   - 或 https://chromedriver.storage.googleapis.com/index.html

2. 根据您的Chrome版本下载对应的ChromeDriver：
   - 对于Chrome 143.x.x.x，下载对应版本的ChromeDriver
   - 下载mac-arm64版本（适用于Apple Silicon Mac）或mac-x64版本（适用于Intel Mac）

3. 解压下载的文件

### 3. 放置ChromeDriver
将下载的ChromeDriver可执行文件放置到以下目录：
```
My-Web-UI-Automation-Framework/webdriver/chromedriver-mac-arm64/chromedriver
```

### 4. 设置权限
在终端中运行以下命令以确保ChromeDriver可执行：
```bash
chmod +x My-Web-UI-Automation-Framework/webdriver/chromedriver-mac-arm64/chromedriver
```

## Firefox GeckoDriver 手动下载指南

如果需要使用Firefox浏览器：

### 1. 下载GeckoDriver
1. 访问国内镜像站点：
   - https://registry.npmmirror.com/-/binary/geckodriver/
   - 或 https://github.com/mozilla/geckodriver/releases

2. 下载适合macOS的版本

### 2. 放置GeckoDriver
将下载的GeckoDriver可执行文件放置到以下目录：
```
My-Web-UI-Automation-Framework/webdriver/geckodriver/geckodriver
```

### 3. 设置权限
```bash
chmod +x My-Web-UI-Automation-Framework/webdriver/geckodriver/geckodriver
```

## 验证设置

完成以上步骤后，您可以运行测试来验证WebDriver是否配置正确：
```bash
cd My-Web-UI-Automation-Framework
python -c "from src.common.webdriver_manager import get_driver_by_type; driver = get_driver_by_type('chrome'); print('ChromeDriver 加载成功'); driver.quit()"
```

## 注意事项

- 项目遵循"本地优先"策略，会首先尝试使用本地WebDriver
- 只有当本地找不到WebDriver时，才会尝试自动下载
- 手动下载的WebDriver将确保在任何网络环境下都能正常工作