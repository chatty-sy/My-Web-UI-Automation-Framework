from src.page_objects.login_page import LoginPage
from src.common.test_data import test_data
from src.common.assertions import assertions
import pytest
import allure

@allure.feature("登录模块")
class TestLogin:

    """
    测试登录功能
    """
    login_data = test_data.get_test_data('login.yaml','F')

    @allure.story("用户不存在/密码错误")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.parametrize("data", login_data)
    @pytest.mark.smoke  # 冒烟测试标记
    @pytest.mark.regression  # 回归测试标记
    def test_login_with_wrong(self,driver,data):
        """
        测试登录功能 - 错误凭据
        """
        with allure.step(f"使用错误凭据登录: 用户名={data['username']}, 密码={data['password']}"):
            login_page = LoginPage(driver)
            
            with allure.step("打开登录页面默认登陆页，None时取默认"):
                login_page.open_login_page()
            
            with allure.step(f"输入用户名: {data['username']}"):
                login_page.input_username(data['username'])
            
            with allure.step(f"输入密码: {data['password']}"):
                login_page.input_password(data['password'])
            
            with allure.step("点击登录按钮"):
                login_page.click_login_button()
            
            with allure.step("验证错误提示信息"):
                expected_message = '用户不存在/密码错误'
                actual_message = login_page.get_tooltip()
                
                # 添加附件以便在报告中查看实际消息
                allure.attach(f"预期消息: {expected_message}\n实际消息: {actual_message}",
                             name="消息对比", attachment_type=allure.attachment_type.TEXT)
                
                assertions.assert_equal(actual_message, expected_message, '提示信息有误')

    login_data = test_data.get_test_data('login.yaml', 'T')

    @allure.story("登陆成功")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.parametrize("data", login_data)
    @pytest.mark.smoke  # 冒烟测试标记
    @pytest.mark.regression  # 回归测试标记
    def test_login_success(self, driver, data):
        """
        测试登录功能 - 成功登录
        """
        with allure.step(f"使用正确凭据登录: 用户名={data['username']}, 密码={data['password']}"):
            login_page = LoginPage(driver)
            
            with allure.step("打开登录页面"):
                login_page.open_login_page()
            
            with allure.step(f"输入用户名: {data['username']}"):
                login_page.input_username(data['username'])
            
            with allure.step(f"输入密码: {data['password']}"):
                login_page.input_password(data['password'])
            
            with allure.step("点击登录按钮并验证跳转"):
                actual_url_path = login_page.click_login_button()
                expected_url_path = '/index'
                
                # 添加附件以便在报告中查看URL路径
                allure.attach(f"预期路径: {expected_url_path}\n实际路径: {actual_url_path}",
                             name="URL路径对比", attachment_type=allure.attachment_type.TEXT)
                
                assertions.assert_equal(actual_url_path, expected_url_path, '登陆后未访问预期地址')

    @pytest.mark.skip(reason="临时跳过此测试，功能待开发")
    def test_skipped_example(self, driver):
        """
        示例：被跳过的测试
        """
        pass

    @pytest.mark.skipif(True, reason="条件满足时跳过")
    def test_skipif_example(self, driver):
        """
        示例：条件满足时跳过的测试
        """
        pass

    @pytest.mark.xfail(reason="预期会失败的测试")
    def test_xfail_example(self, driver):
        """
        示例：预期会失败的测试
        """
        assert False  # 故意失败以演示xfail