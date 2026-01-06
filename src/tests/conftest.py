from datetime import datetime
from pathlib import Path
import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from src.common.config import config
from src.common.logger import logger
from src.common.webdriver_manager import get_driver_by_type
# from src.common.utils import take_screenshot


current_file = Path(__file__).resolve()
SCREENSHOT_DIR = current_file.parent.parent.parent / "screenshots"
if not SCREENSHOT_DIR.exists():
    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)

@pytest.fixture(scope="session")
def browser_type():
    """返回浏览器类型"""
    return config.get_browser_type()

@pytest.fixture(scope="module")
def driver(browser_type):
    """创建浏览器驱动，每个测试函数执行前创建，执行后关闭"""
    logger.info(f"开始初始化 {browser_type} 浏览器驱动")
    
    # 根据配置创建相应的浏览器驱动
    driver = get_driver_by_type(browser_type, config.get_browser_headless())
    
    # 设置窗口大小
    window_size = config.get_browser_window_size()
    width, height = map(int, window_size.split(','))
    driver.set_window_size(width, height)
    
    logger.info(f"{browser_type} 浏览器驱动初始化完成")
    yield driver
    
    # 测试结束后关闭浏览器
    logger.info(f"关闭 {browser_type} 浏览器驱动")
    driver.quit()


def take_screenshot(driver, test_name):
    """截图方法：生成唯一的截图文件名并返回截图二进制数据"""
    # 生成带时间戳的截图文件名（避免重名）
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    screenshot_name = f"{test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOT_DIR / screenshot_name

    # 执行截图并保存
    try:
        driver.implicitly_wait(0.)
        driver.save_screenshot(str(screenshot_path))
        print(f"\n截图已保存至：{screenshot_path}")
        
        # 读取截图文件并返回二进制数据
        with open(screenshot_path, "rb") as f:
            return f.read()
    except Exception as e:
        print(f"\n截图失败：{str(e)}")
        return None


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """pytest钩子函数：监听用例执行结果，失败时截图并嵌入Allure报告"""
    # 获取用例执行结果的报告对象
    outcome = yield
    rep = outcome.get_result()

    # 仅当用例执行失败（failed/error）且有driver fixture时截图
    if rep.when == "call" and rep.failed:
        # 尝试从用例的fixture中获取driver实例
        try:
            driver = item.funcargs["driver"]
            # 用例名称作为截图前缀
            test_name = item.nodeid.replace("::", "_").replace("/", "_")
            screenshot_bytes = take_screenshot(driver, test_name)  # 接收截图二进制数据

            # 新增：将截图嵌入Allure报告
            if screenshot_bytes:
                with allure.step("失败场景截图"):
                    allure.attach(
                        screenshot_bytes,
                        name=f"{test_name}_失败截图",
                        attachment_type=allure.attachment_type.PNG
                    )
                print(f"\n截图已嵌入到Allure报告中")
        except KeyError:
            print("\n未找到driver fixture，跳过截图")
        except Exception as e:
            print(f"\n截图过程出错：{str(e)}")


@allure.step("执行登录操作")
def perform_login(driver):
    """
    执行登录操作
    :param driver: 浏览器驱动实例
    """
    from src.page_objects.login_page import LoginPage
    login_page = LoginPage(driver)
    login_page.open_login_page()
    login_page.input_username(config.get_test_username())
    login_page.input_password(config.get_test_password())
    login_page.click_login_button()


@pytest.fixture(scope="module")
def login_driver(driver):
    """
    登录测试用例执行前的初始化操作
    :param driver: 浏览器驱动实例
    :return: 登录后的浏览器驱动实例
    """
    with allure.step("初始化登录"):
        perform_login(driver)
    yield driver