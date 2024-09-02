# 1、导包
import unittest
from parameterized import parameterized

# 2、定义测试类
from 软件测试.test_login import login

data = [
    ("admin", '123456', "登录成功"),
    ("root", '123456', "登录失败"),
    ("admin", '123123', "登录失败"),
    ("aaa", '123123', "登录失败")
]


class TestLogin(unittest.TestCase):
    # 4、组织测试数据并传参（装饰器 @）
    @parameterized.expand(data)
    # 3、书写测试方法（用到的测试数据使用变量代替）
    def test_login(self, username, password, expect):
        self.assertEqual(expect, login(username, password))
