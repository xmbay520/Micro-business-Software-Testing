import unittest

from 软件测试.test_login import login

'''
class Test_login(unittest.TestCase):
    def test_up_ok(self):
        if login("admin", '123456') == "登录成功":
            print("测试通过")
        else:
            print("测试失败")
    def test_u_error(self):
        if login("root", '123456') == "登录失败":
            print("测试通过")
        else:
            print("测试失败")
    def test_p_error(self):
        if login("admin", '123123') == "登录失败":
            print("测试通过")
        else:
            print("测试失败")

    def test_up_error(self):
        if login("aaa", '123123') == "登录失败":
            print("测试通过")
        else:
            print("测试失败")
'''
class TestLogin(unittest.TestCase):
    def test_up_ok(self):
        self.assertEqual('登录成功', login("admin", '123456'))
    def test_u_error(self):
        self.assertEqual('登录失败', login("root", '123456'))
    def test_p_error(self):
        self.assertEqual('登录失败', login("admin", '123123'))
    def test_up_error(self):
        self.assertEqual('登录失败', login("aaa", '123123'))