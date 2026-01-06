import time
from urllib.parse import urlparse
import allure

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By  # 仍需导入By类，用于内部转换
from selenium.common.exceptions import (
    NoSuchElementException,
    ElementNotVisibleException,
    ElementNotInteractableException,
    TimeoutException
)
from src.common.config import config
from src.common.logger import logger

class BasePage:
    """
    页面基类
    """
    def __init__(self, driver):
        self.driver = driver
        self.base_url = config.get_test_base_url()
        self.wait_timeout = config.get_test_timeout()
        self.wait = WebDriverWait(
            driver=self.driver,
            timeout=self.wait_timeout,
            poll_frequency=0.5,
            ignored_exceptions=[NoSuchElementException]
        )
        # 核心：建立字符串定位类型与By类的映射字典
        self.locator_type_map = {
            # 常用定位类型（全小写，兼容大小写输入）
            'id': By.ID,
            'name': By.NAME,
            'xpath': By.XPATH,
            'css': By.CSS_SELECTOR,
            'class': By.CLASS_NAME,
            'class_name': By.CLASS_NAME,  # 兼容两种字符串写法
            'tag': By.TAG_NAME,
            'tag_name': By.TAG_NAME,
            'link_text': By.LINK_TEXT,
            'partial_link_text': By.PARTIAL_LINK_TEXT
        }
    def _convert_locator(self, locator: tuple) -> tuple:
        """
        私有方法：将字符串格式locator转换为Selenium可识别的格式
        :param locator: 原始locator，支持 ('id', 'xxxx') 或 (By.ID, 'xxxx')
        :return: 转换后的locator (By.XX, 定位表达式)
        :raise: ValueError - 不支持的定位类型
        """
        if len(locator) != 2:
            raise ValueError(f"locator格式无效，必须是长度为2的元组，当前：{locator}")

        loc_type, loc_expr = locator
        # 若已经是By类类型（如By.ID），直接返回，兼容传统格式
        if isinstance(loc_type, By):
            return locator

        # 若为字符串类型，转换为对应的By常量（忽略大小写）
        if isinstance(loc_type, str):
            loc_type_lower = loc_type.lower()  # 兼容 'ID'、'XPath' 等大小写写法
            if loc_type_lower in self.locator_type_map:
                by_type = self.locator_type_map[loc_type_lower]
                logger.debug(f"成功转换locator：{locator} -> ({by_type}, {loc_expr})")
                return (by_type, loc_expr)
            else:
                raise ValueError(
                    f"不支持的定位类型：{loc_type}，支持的类型有：{list(self.locator_type_map.keys())}"
                )

        # 既不是By类型也不是字符串，抛出异常
        raise ValueError(
            f"locator类型无效，定位类型必须是字符串或By常量，当前：{type(loc_type)}"
        )

    @allure.step("打开页面: {url}")
    def open(self, url: str = None):
        """
        打开页面
        :param url: 要打开的页面URL，默认为配置文件中的base_url
        """
        if url is None:
            url = self.base_url
        self.driver.get(url)
        logger.info(f"打开页面：{url}")

    # 改造 _find_element 方法：先转换locator，再查找元素
    def _find_element(self, locator: tuple):
        """
        私有方法：查找单个元素（支持字符串格式locator）
        :param locator: 元素定位器，支持 ('id', 'xxxx') 或 (By.ID, 'xxxx')
        :return: WebElement实例
        """
        try:
            # 第一步：转换locator格式
            converted_locator = self._convert_locator(locator)
            # 第二步：正常查找元素（逻辑不变）
            element = self.wait.until(
                EC.presence_of_element_located(converted_locator),
                message=f"超时未找到元素：{locator}（转换后：{converted_locator}）"
            )
            logger.info(f"成功找到元素：{locator}")
            return element
        except TimeoutException as e:
            logger.error(f"查找元素失败：{locator}，异常信息：{str(e)}")
            raise

    # 改造 _find_elements 方法：同样先转换locator
    def _find_elements(self, locator: tuple):
        """
        私有方法：查找多个元素（支持字符串格式locator）
        :param locator: 元素定位器，支持 ('id', 'xxxx') 或 (By.ID, 'xxxx')
        :return: WebElement列表
        """
        try:
            # 第一步：转换locator格式
            converted_locator = self._convert_locator(locator)
            # 第二步：正常查找元素列表（逻辑不变）
            elements = self.wait.until(
                EC.presence_of_all_elements_located(converted_locator),
                message=f"超时未找到元素列表：{locator}（转换后：{converted_locator}）"
            )
            logger.info(f"成功找到元素列表，数量：{len(elements)}，定位器：{locator}")
            return elements
        except TimeoutException as e:
            logger.error(f"查找元素列表失败：{locator}，异常信息：{str(e)}")
            raise

# 点击
    @allure.step("点击元素: {locator}")
    def click(self, locator: tuple):
        try:
            # 自动使用转换后的locator（因为内部调用了 _find_element 或直接等待）
            element = self.wait.until(
                EC.element_to_be_clickable(self._convert_locator(locator)),
                message=f"元素不可点击：{locator}"
            )
            element.click()
            logger.info(f"成功点击元素：{locator}")
        except (ElementNotInteractableException, TimeoutException) as e:
            logger.error(f"点击元素失败：{locator}，异常信息：{str(e)}")
            raise

    @allure.step("在元素 {locator} 中输入文本: {text}")
    def input_text(self, locator: tuple, text: str):
        try:
            element = self._find_element(locator)
            element.clear()
            element.send_keys(text)
            logger.info(f"成功在元素{locator}中输入文本：{text}")
        except (ElementNotVisibleException, Exception) as e:
            logger.error(f"输入文本失败：{locator}，文本：{text}，异常信息：{str(e)}")
            raise
            
    @allure.step("获取元素文本: {locator}")
    def get_element_text(self, locator: tuple) -> str:
        """
        获取元素文本内容
        :param locator: 元素定位器
        :return: 元素文本
        """
        try:
            element = self._find_element(locator)
            text = element.text
            logger.info(f"成功获取元素{locator}的文本：{text}")
            return text
        except Exception as e:
            logger.error(f"获取元素文本失败：{locator}，异常信息：{str(e)}")
            raise

    @allure.step("获取元素属性: {locator} -> {attr_name}")
    def get_element_attribute(self, locator: tuple, attr_name: str) -> str:
        """
        获取元素属性值（如href、value、class等）
        :param locator: 元素定位器
        :param attr_name: 属性名称
        :return: 属性值
        """
        try:
            element = self._find_element(locator)
            attr_value = element.get_attribute(attr_name)
            logger.info(f"成功获取元素{locator}的{attr_name}属性值：{attr_value}")
            return attr_value
        except Exception as e:
            logger.error(f"获取元素属性失败：{locator}，属性：{attr_name}，异常信息：{str(e)}")
            raise

    @allure.step("检查元素是否存在: {locator}")
    def is_element_exist(self, locator: tuple) -> bool:
        """
        判断元素是否存在（不抛出异常，返回布尔值）
        :param locator: 元素定位器
        :return: True（存在）/ False（不存在）
        """
        try:
            self._find_element(locator)
            return True
        except Exception:
            logger.warning(f"元素不存在：{locator}")
            return False

    @allure.step("切换到窗口: {window_index}")
    def switch_to_window(self, window_index: int = 0):
        """
        切换窗口（根据索引）
        :param window_index: 窗口索引（0为第一个窗口，1为第二个，以此类推）
        """
        try:
            # 获取所有窗口句柄
            window_handles = self.driver.window_handles
            if window_index >= len(window_handles):
                raise IndexError(f"窗口索引超出范围，当前仅存在{len(window_handles)}个窗口")
            # 切换窗口
            self.driver.switch_to.window(window_handles[window_index])
            logger.info(f"成功切换到第{window_index+1}个窗口")
        except IndexError as e:
            logger.error(f"切换窗口失败：{str(e)}")
            raise
        except Exception as e:
            logger.error(f"切换窗口异常：{str(e)}")
            raise

    @allure.step("切换到iframe")
    def switch_to_frame(self, locator: tuple = None, frame_index: int = None):
        """
        切换iframe（支持元素定位或索引定位）
        :param locator: iframe元素定位器（二选一）
        :param frame_index: iframe索引（二选一）
        """
        try:
            if locator is not None:
                # 根据元素定位切换
                frame_element = self._find_element(locator)
                self.driver.switch_to.frame(frame_element)
                logger.info(f"成功切换到iframe：{locator}")
            elif frame_index is not None:
                # 根据索引切换
                self.driver.switch_to.frame(frame_index)
                logger.info(f"成功切换到索引为{frame_index}的iframe")
            else:
                raise ValueError("必须传入locator或frame_index参数")
        except Exception as e:
            logger.error(f"切换iframe失败：{str(e)}")
            raise

    @allure.step("切换回默认内容")
    def switch_to_default_content(self):
        """切换回默认页面（跳出所有iframe）"""
        try:
            self.driver.switch_to.default_content()
            logger.info("成功跳出所有iframe，返回默认页面")
        except Exception as e:
            logger.error(f"跳出iframe失败：{str(e)}")
            raise

    @allure.step("获取当前页面URL")
    def get_current_url(self) -> str:
        """获取当前页面URL"""
        url = self.driver.current_url
        logger.info(f"当前页面URL：{url}")
        return url

    @allure.step("刷新页面")
    def refresh_page(self):
        """刷新当前页面"""
        self.driver.refresh()
        logger.info("成功刷新页面")

    @allure.step("关闭当前页面")
    def close_page(self):
        """关闭当前窗口（不退出driver）"""
        self.driver.close()
        logger.info("成功关闭当前窗口")

    @allure.step("退出浏览器驱动")
    def quit_driver(self):
        """退出driver，关闭所有窗口"""
        self.driver.quit()
        logger.info("成功退出driver，关闭所有浏览器窗口")

    @allure.step("等待页面加载")
    def wait_for_page_load(self, timeout: int = None):
        """
        等待页面完全加载
        :param timeout: 超时时间（默认使用配置中的超时时间）
        """
        timeout = timeout or self.wait_timeout
        try:
            self.wait.until(
                lambda driver: driver.execute_script("return document.readyState") == "complete",
                message=f"页面加载超时（{timeout}秒）"
            )
            logger.info("页面已完全加载")
        except TimeoutException as e:
            logger.error(f"页面加载失败：{str(e)}")
            raise
            
    @allure.step("暂停执行 {seconds} 秒")
    def sleep(self, seconds: float):
        """
        暂停执行
        :param seconds: 暂停时间（秒）
        """
        time.sleep(seconds)
        logger.info(f"已暂停{seconds}秒")

    @allure.step("获取当前页面路径")
    def get_current_url_path(self) -> str:
        result_url = self.get_current_url()
        parsed_url = urlparse(result_url)
        actual_path = parsed_url.path
        return actual_path

