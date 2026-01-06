from src.page_objects.base_page import BasePage
import allure


class UserManagementPage(BasePage):
    """
    用户管理页面对象
    """
    system_management_menu = ('xpath',"//div[contains(@class,'el-submenu__title') and contains(.//span,'系统管理')]")
    user_management_menu = ('xpath',"//li[@role='menuitem']//span[contains(text(),'用户管理')]")

    @allure.step("点击系统管理菜单")
    def click_system_management_menu(self):
        """
        点击系统管理菜单
        """
        self.wait_for_page_load()
        self.click(self.system_management_menu)

    @allure.step("点击用户管理菜单")
    def click_user_management_menu(self):
        """
        点击用户管理菜单
        """
        self.wait_for_page_load()
        self.click(self.user_management_menu)
        self.sleep(5)

