from src.page_objects.base_page import BasePage
import allure
class LoginPage(BasePage):
    """
    登录页面对象
    """
    USERNAME_INPUT = ('xpath',"//input[@placeholder='账号']")
    PASSWORD_INPUT = ('xpath',"//input[@placeholder='密码']")
    LOGIN_BUTTON = ('xpath',"//button[@class='el-button el-button--primary el-button--medium']")
    Tooltip = ('xpath',"//p[@class='el-message__content']")

    def _login(self, username: str, password: str):
        """
        登录操作
        :param username: 用户名
        :param password: 密码
        """
        self.open()
        self.wait_for_page_load()
        self.input_text(self.USERNAME_INPUT, username)
        self.input_text(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    # def login(self, username: str, password: str):
    #     """
    #     登录操作
    #     :param username: 用户名
    #     :param password: 密码
    #     """
    #     self.open()
    #     self.wait_for_page_load()
    #     self.input_text(self.USERNAME_INPUT, username)
    #     self.input_text(self.PASSWORD_INPUT, password)
    #     self.click(self.LOGIN_BUTTON)
    #     self.wait_for_page_load()
    #     self.get_tooltip(self.Tooltip)
    #     self.sleep(5)
    #     return self.get_current_url()

    @allure.step("打开登录页面")
    def open_login_page(self):
        """
        打开登录页面
        """
        self.open()
        self.wait_for_page_load()

    @allure.step("Input username: {username}")
    def input_username(self, username: str):
        """
        输入用户名
        :param username: 用户名
        """
        self.input_text(self.USERNAME_INPUT, username)

    @allure.step("Input password: {password}")
    def input_password(self, password: str):
        """
        输入密码
        :param password: 密码
        """
        self.input_text(self.PASSWORD_INPUT, password)

    @allure.step("点击登录按钮并等待页面加载")
    def click_login_button(self):
        """
        点击登录按钮
        """
        self.click(self.LOGIN_BUTTON)
        self.wait_for_page_load()
        self.sleep(1)
        return self.get_current_url_path()

    @allure.step("获取提示信息")
    def get_tooltip(self):
        """
        获取提示信息
        :param element: 提示元素
        """
        self.wait_for_page_load()
        return self.get_element_text(self.Tooltip)


