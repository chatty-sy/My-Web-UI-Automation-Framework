from src.page_objects.user_management_page import UserManagementPage
import pytest
import allure


@allure.feature("用户管理功能")
class TestUserManagement:
    """
    测试用户管理功能
    """

    @allure.story("用户管理页面访问")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_user_management(self,login_driver):
        with allure.step("访问用户管理页面"):
            user_management_page = UserManagementPage(login_driver)
            
            with allure.step("点击系统管理菜单"):
                user_management_page.click_system_management_menu()
            
            with allure.step("点击用户管理菜单"):
                user_management_page.click_user_management_menu()
        user_management_page = UserManagementPage(login_driver)
        user_management_page.click_system_management_menu()
        user_management_page.click_user_management_menu()