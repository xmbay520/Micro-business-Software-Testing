import json
import unittest
from parameterized import parameterized

from 软件测试.test_login import login
def build_data():
    my_list = []
    with open("./wanzheng.json", 'r', encoding='utf-8') as f:
        data = json.load(f)
        for i in data:
            list = (i.get("username"), i.get("password"), i.get("expect"))
            my_list.append(list)
    return my_list

class TestLogin(unittest.TestCase):
    # def setUp(self):
    #     print("输入网址：")
    # def tearDown(self):
    #     print("关闭当前页")
    #
    # @classmethod
    # def setUpClass(cls):
    #     print("打开浏览器")
    # @classmethod
    # def tearDownClass(cls):
    #     print("关闭浏览器")

    @parameterized.expand(build_data())
    def test_login(self, username, password, expect):
        self.assertEqual(expect, login(username, password))