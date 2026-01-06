"""
WebDriver管理工具
用于自动检测和下载适当的WebDriver
"""
from pathlib import Path
import platform
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions


def get_chrome_driver_local(headless=False):
    """使用本地路径的Chrome WebDriver"""
    options = ChromeOptions()
    if headless:
        options.add_argument('--headless')
        options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    # 使用相对路径查找chromedriver
    # 从项目根目录开始构建路径
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent
    
    # 根据操作系统选择合适的chromedriver
    system = platform.system().lower()
    
    if system == "windows":
        chromedriver_path = project_root / "webdriver" / "chromedriver-windows" / "chromedriver.exe"
    elif system == "darwin":  # macOS
        chromedriver_path = project_root / "webdriver" / "chromedriver-mac-arm64" / "chromedriver"
    else:  # linux
        chromedriver_path = project_root / "webdriver" / "chromedriver-linux64" / "chromedriver"
    
    print(f"尝试使用本地ChromeDriver路径: {chromedriver_path}")
    
    # 检查文件是否存在
    if not chromedriver_path.exists():
        print(f"ChromeDriver文件不存在: {chromedriver_path}")
        
        # 创建目录（如果不存在）
        chromedriver_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 提示用户下载ChromeDriver
        print(f"请手动下载对应版本的ChromeDriver并放置到以下路径:")
        print(f"  {chromedriver_path}")
        print(f"  ")
        print(f"下载步骤:")
        print(f"  1. 检查Chrome浏览器版本: 在浏览器地址栏输入 chrome://version")
        print(f"  2. 访问ChromeDriver下载页面:")
        print(f"     - 官方网站: https://chromedriver.chromium.org/downloads")
        print(f"     - 国内镜像1: https://chromedriver.storage.googleapis.com/index.html")
        print(f"  3. 下载与Chrome版本匹配的ChromeDriver")
        print(f"  4. 将解压后的chromedriver文件放置到上述路径")
        print(f"  5. 在Mac/Linux上执行: chmod +x {chromedriver_path}")
        
        raise FileNotFoundError(f"ChromeDriver not found at: {chromedriver_path}")
    
    print(f"找到ChromeDriver文件: {chromedriver_path}")
    service = ChromeService(executable_path=str(chromedriver_path))
    return webdriver.Chrome(options=options, service=service)


def get_firefox_driver_local(headless=False):
    """使用本地路径的Firefox WebDriver"""
    options = FirefoxOptions()
    if headless:
        options.add_argument('--headless')
    
    # Firefox driver路径
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent
    
    geckodriver_path = project_root / "webdriver" / "geckodriver" / "geckodriver"
    
    # 检查文件是否存在
    if not geckodriver_path.exists():
        print(f"GeckoDriver文件不存在: {geckodriver_path}")
        
        # 创建目录（如果不存在）
        geckodriver_path.parent.mkdir(parents=True, exist_ok=True)
        
        # 提示用户下载GeckoDriver
        print(f"请手动下载对应版本的GeckoDriver并放置到以下路径:")
        print(f"  {geckodriver_path}")
        print(f"  ")
        print(f"下载步骤:")
        print(f"  1. 检查Firefox浏览器版本: 在浏览器地址栏输入 about:support")
        print(f"  2. 访问GeckoDriver下载页面:")
        print(f"     - 官方网站: https://github.com/mozilla/geckodriver/releases")
        print(f"     - 国内镜像1: https://registry.npmmirror.com/-/binary/geckodriver/")
        print(f"     - 国内镜像2: https://npm.taobao.org/mirrors/geckodriver/")
        print(f"  3. 下载与系统匹配的GeckoDriver")
        print(f"  4. 将解压后的geckodriver文件放置到上述路径")
        print(f"  5. 在Mac/Linux上执行: chmod +x {geckodriver_path}")
        
        raise FileNotFoundError(f"GeckoDriver not found at: {geckodriver_path}")
    
    service = FirefoxService(executable_path=str(geckodriver_path))
    return webdriver.Firefox(options=options, service=service)


def get_chrome_driver_auto_download(headless=False):
    """提示用户手动下载Chrome WebDriver"""
    options = ChromeOptions()
    if headless:
        options.add_argument('--headless')
        options.add_argument('--disable-gpu')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    
    # 提示用户需要手动下载ChromeDriver
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent
    chromedriver_path = ""
    
    # 根据操作系统确定路径
    system = platform.system().lower()
    if system == "windows":
        chromedriver_path = project_root / "webdriver" / "chromedriver-windows" / "chromedriver.exe"
    elif system == "darwin":  # macOS
        chromedriver_path = project_root / "webdriver" / "chromedriver-mac-arm64" / "chromedriver"
    else:  # linux
        chromedriver_path = project_root / "webdriver" / "chromedriver-linux64" / "chromedriver"
    
    raise FileNotFoundError(f"ChromeDriver未找到: {chromedriver_path}\n请手动下载对应版本的ChromeDriver并放置到该路径")


def get_firefox_driver_auto_download(headless=False):
    """提示用户手动下载Firefox WebDriver"""
    options = FirefoxOptions()
    if headless:
        options.add_argument('--headless')
    
    # 提示用户需要手动下载GeckoDriver
    current_file = Path(__file__).resolve()
    project_root = current_file.parent.parent.parent
    geckodriver_path = project_root / "webdriver" / "geckodriver" / "geckodriver"
    
    raise FileNotFoundError(f"GeckoDriver未找到: {geckodriver_path}\n请手动下载对应版本的GeckoDriver并放置到该路径")


def get_driver_by_type(browser_type, headless=False):
    """根据浏览器类型获取WebDriver，仅使用本地路径"""
    if browser_type == 'chrome':
        return get_chrome_driver_local(headless)
    elif browser_type == 'firefox':
        return get_firefox_driver_local(headless)
    else:
        raise ValueError(f"不支持的浏览器类型: {browser_type}")