import unittest

class TestLogin(unittest.TestCase):
    def setUp(self):
        print("输入网址。。。")
    def tearDown(self):
        print("关闭当前页面。。。")

    @classmethod
    def setUpClass(cls):
        print("1 打开浏览器")
    @classmethod
    def tearDownClass(cls):
        print("5 关闭浏览器")

    def test_login1(self):
        print("输入正确的账户密码---登录1")
    def test_login(self):
        print("输入错误的账户密码---登录2")