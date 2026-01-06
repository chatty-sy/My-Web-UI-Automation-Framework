from src.page_objects.home_page import HomePage
from src.common.assertions import assertions
import pytest
import allure


@allure.feature("首页模块")
class TestHomePage:

    @allure.story("系统管理菜单操作")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_system_management_oppen(self,login_driver):
        with allure.step("验证系统管理菜单点击后可正常展开"):
            homepage = HomePage(login_driver)
            actual = homepage.click_system_management()
            assertions.assert_contains(actual,'is-opened','点击系统管理菜单后，系统管理菜单未展开')

    @allure.story("系统管理菜单操作")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_system_management_close(self,login_driver):
        with allure.step("验证系统管理菜单展开后可正常收缩"):
            homepage = HomePage(login_driver)
            actual = homepage.click_system_management()
            assertions.assert_not_contains(actual, 'is-opened', '点击系统管理菜单后，系统管理菜单未收缩')
    
    @allure.story("系统监控菜单操作")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_system_monitor_oppen(self,login_driver):
        with allure.step("验证系统监控菜单点击后可正常展开"):
            homepage = HomePage(login_driver)
            actual = homepage.click_system_monitor()
            assertions.assert_contains(actual,'is-opened','点击系统监控菜单后，系统管理菜单未展开')

    @allure.story("系统监控菜单操作")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_system_monitor_close(self,login_driver):
        with allure.step("验证系统监控菜单展开后可正常收缩"):
            homepage = HomePage(login_driver)
            actual = homepage.click_system_monitor()
            
            # 添加附件显示实际结果
            allure.attach(f"实际结果: {actual}",
                         name="系统监控菜单状态", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_not_contains(actual, 'is-opened', '点击系统监控菜单后，系统监控菜单未收缩')

    @allure.story("用户管理菜单跳转")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_user_management_open(self,login_driver):
        with allure.step("验证用户管理菜单跳转正确"):
            homepage = HomePage(login_driver)
            actual_url = homepage.click_user_management()
            expected_url = '/system/user'
            
            # 添加附件显示URL对比
            allure.attach(f"预期URL: {expected_url}\n实际URL: {actual_url}",
                         name="用户管理菜单URL对比", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_equal(actual_url, expected_url, '点击菜单后未访问预期地址')

    @allure.story("角色管理菜单跳转")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_role_manage_open(self,login_driver):
        with allure.step("验证角色管理菜单跳转正确"):
            homepage = HomePage(login_driver)
            actual_url = homepage.click_role_manage()
            expected_url = '/system/role'
            
            # 添加附件显示URL对比
            allure.attach(f"预期URL: {expected_url}\n实际URL: {actual_url}",
                         name="角色管理菜单URL对比", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_equal(actual_url, expected_url, '点击菜单后未访问预期地址')

    @allure.story("菜单管理菜单跳转")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_menu_manage_open(self,login_driver):
        with allure.step("验证菜单管理菜单跳转正确"):
            homepage = HomePage(login_driver)
            actual_url = homepage.click_menu_manage()
            expected_url = '/system/menu'
            
            # 添加附件显示URL对比
            allure.attach(f"预期URL: {expected_url}\n实际URL: {actual_url}",
                         name="菜单管理菜单URL对比", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_equal(actual_url, expected_url, '点击菜单后未访问预期地址')

    @allure.story("部门管理菜单跳转")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_dept_manage_open(self,login_driver):
        with allure.step("验证部门管理菜单跳转正确"):
            homepage = HomePage(login_driver)
            actual_url = homepage.click_dept_manage()
            expected_url = '/system/dept'
            
            # 添加附件显示URL对比
            allure.attach(f"预期URL: {expected_url}\n实际URL: {actual_url}",
                         name="部门管理菜单URL对比", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_equal(actual_url, expected_url, '点击菜单后未访问预期地址')

    @allure.story("岗位管理菜单跳转")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_post_manage_open(self,login_driver):
        with allure.step("验证岗位管理菜单跳转正确"):
            homepage = HomePage(login_driver)
            actual_url = homepage.click_post_manage()
            expected_url = '/system/post'
            
            # 添加附件显示URL对比
            allure.attach(f"预期URL: {expected_url}\n实际URL: {actual_url}",
                         name="岗位管理菜单URL对比", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_equal(actual_url, expected_url, '点击菜单后未访问预期地址')

    @allure.story("在线用户菜单跳转")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_online_user_monitor_open(self, login_driver):
        with allure.step("验证在线用户菜单跳转正确"):
            homepage = HomePage(login_driver)
            actual_url = homepage.click_online_user_monitor()
            expected_url = '/monitor/online'
            
            # 添加附件显示URL对比
            allure.attach(f"预期URL: {expected_url}\n实际URL: {actual_url}",
                         name="在线用户菜单URL对比", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_equal(actual_url, expected_url, '点击菜单后未访问预期地址')

    @allure.story("定时任务菜单跳转")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.smoke
    def test_scheduled_task_manage_open(self, login_driver):
        with allure.step("验证定时任务菜单跳转正确"):
            homepage = HomePage(login_driver)
            actual_url = homepage.click_scheduled_task_manage()
            expected_url = '/monitor/job'
            
            # 添加附件显示URL对比
            allure.attach(f"预期URL: {expected_url}\n实际URL: {actual_url}",
                         name="定时任务菜单URL对比", attachment_type=allure.attachment_type.TEXT)
            
            assertions.assert_equal(actual_url, expected_url, '点击菜单后未访问预期地址')