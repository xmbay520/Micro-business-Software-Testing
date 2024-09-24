import pytest
from selenium.webdriver.common.by import By
from utils import DriverUtil, get_alert_msg
from v4.index_page import IndexTask
from v4.login_page import LoginTask


class TestLogin(object):
    def setup_class(self):
        self.driver = DriverUtil.get_driver()  # 获取浏览器对象
        self.index_task = IndexTask()   # 实例化首页业务层对象
        self.login_task = LoginTask()   # 实例化登录页面业务层对象

    def teardown_class(self):
        DriverUtil.quit_driver()  # 退出浏览器对象

    def setup_method(self):
        self.driver.get("https://hmshop-test.itheima.net/")
        self.index_task.go_to_login()       # 跳转登录

    def teardown_method(self):
        pass

    def test_account_does_not_exist(self):
        # # 1、点击首页的"登录"链接，进入登录页面
        # self.driver.find_element(By.LINK_TEXT, "登录").click()
        # 2、输入一个不存在的用户名
        # self.driver.find_element(By.ID, "username").send_keys("13811110001")
        # # 3、输入密码
        # self.driver.find_element(By.ID, "password").send_keys("123456")
        # # 4、输入验证码
        # self.driver.find_element(By.ID, 'verify_code').send_keys("8888")
        # # 5、点击登录按钮
        # self.driver.find_element(By.NAME, "sbtbutton").click()

        self.login_task.login_method("13811110001", "123456", "8888")

        # 6、获取错误提示信息
        msg = get_alert_msg()
        print("错误信息为：", msg)

    def test_wrong_password(self):
        # # 1、点击首页的"登录"链接，进入登录页面
        # self.driver.find_element(By.LINK_TEXT, '登录').click()
        # # 2、输入用户名
        # self.driver.find_element(By.ID, 'username').send_keys("13800001111")
        # # 3、输入一个错误的密码
        # self.driver.find_element(By.ID, 'password').send_keys("error")
        # # 4、输入验证码
        # self.driver.find_element(By.ID, 'verify_code').send_keys("8888")
        # # 5、点击登录按钮
        # self.driver.find_element(By.NAME, 'sbtbutton').click()

        self.login_task.login_method("13800001111", "error", "8888")

        # 6、获取错误提示信息
        msg = get_alert_msg()
        print("错误信息为：", msg)

if __name__ == '__main__':
    pytest.main(['-s', 'tpshop_login4'])