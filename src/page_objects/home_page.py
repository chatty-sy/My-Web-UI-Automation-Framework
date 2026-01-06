from src.page_objects.base_page import BasePage
import allure


class HomePage(BasePage):
    '''
    首页页面对象
    '''
    # 系统管理菜单 SystemManage
    system_manage = ('xpath',"//span[contains(text(),'系统管理')]")
    system_manage_li = ('xpath',"//span[contains(text(),'系统管理')]/../..")

    # 用户管理 UserManageMent
    user_management = ('xpath',"//span[contains(text(),'用户管理')]")
    # 角色管理 RoleManage
    role_manage = ('xpath',"//span[contains(text(),'角色管理')]")
    # 菜单管理 MenuManage
    menu_manage = ('xpath',"//span[contains(text(),'菜单管理')]")
    # 部门管理 DeptManage
    dept_manage = ('xpath',"//span[contains(text(),'部门管理')]")
    # 岗位管理 PostManagePage
    post_manage = ('xpath',"//span[contains(text(),'岗位管理')]")

    # 系统监控菜单位置 SystemMonitor
    system_monitor = ('xpath',"//span[contains(text(),'系统监控')]")
    system_monitor_li = ('xpath',"//span[contains(text(),'系统监控')]/../..")

    # 在线用户 OnlineUserMonitor
    online_user_monitor = ('xpath',"//span[contains(text(),'在线用户')]")
    # 定时任务 ScheduledTaskManage
    scheduled_task_manage = ('xpath',"//a[@href='/monitor/job']//li[@role='menuitem']")

    # 系统管理菜单点击
    @allure.step("点击系统管理菜单")
    def click_system_management(self):
        self.click(self.system_manage)
        value = self.get_element_attribute(self.system_manage_li,'class')
        self.sleep(1)
        return value

    # 系统监控菜单点击
    @allure.step("点击系统监控菜单")
    def click_system_monitor(self):
        self.click(self.system_monitor)
        value = self.get_element_attribute(self.system_monitor_li,'class')
        self.sleep(1)
        return value

    # 用户管理菜单点击
    @allure.step("点击用户管理菜单")
    def click_user_management(self):
        if 'is-opened' not in self.get_element_attribute(self.system_manage_li,'class'):
            self.click(self.system_manage)
        self.click(self.user_management)
        self.sleep(1)
        return self.get_current_url_path()


    # 角色管理菜单点击
    @allure.step("点击角色管理菜单")
    def click_role_manage(self):
        if 'is-opened' not in self.get_element_attribute(self.system_manage_li,'class'):
            self.click(self.system_manage)
        self.click(self.role_manage)
        self.sleep(1)
        return self.get_current_url_path()
        
    # 菜单管理菜单点击
    @allure.step("点击菜单管理菜单")
    def click_menu_manage(self):
        if 'is-opened' not in self.get_element_attribute(self.system_manage_li,'class'):
            self.click(self.system_manage)
        self.click(self.menu_manage)
        self.sleep(1)
        return self.get_current_url_path()

    # 部门管理菜单点击
    @allure.step("点击部门管理菜单")
    def click_dept_manage(self):
        if 'is-opened' not in self.get_element_attribute(self.system_manage_li,'class'):
            self.click(self.system_manage)
        self.click(self.dept_manage)
        self.sleep(1)
        return self.get_current_url_path()

    # 岗位管理菜单点击
    @allure.step("点击岗位管理菜单")
    def click_post_manage(self):
        if 'is-opened' not in self.get_element_attribute(self.system_manage_li,'class'):
            self.click(self.system_manage)
        self.click(self.post_manage)
        self.sleep(1)
        return self.get_current_url_path()
        
    # 在线用户菜单点击
    @allure.step("点击在线用户菜单")
    def click_online_user_monitor(self):
        if 'is-opened' not in self.get_element_attribute(self.system_monitor_li,'class'):
            self.click(self.system_monitor)
        self.click(self.online_user_monitor)
        self.sleep(1)
        return self.get_current_url_path()

    # 定时任务菜单点击
    @allure.step("点击定时任务菜单")
    def click_scheduled_task_manage(self):
        if 'is-opened' not in self.get_element_attribute(self.system_monitor_li,'class'):
            self.click(self.system_monitor)
        self.click(self.scheduled_task_manage)
        self.sleep(1)
        return self.get_current_url_path()





