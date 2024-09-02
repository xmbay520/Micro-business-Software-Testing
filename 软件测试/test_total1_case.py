import json
import unittest
from parameterized import parameterized

from 软件测试.test_login import login

my_list = []
with open("./wanzheng.json", 'r', encoding='utf-8') as f:
    result = json.load(f)
    for i in result:
        data = (i.get("username"), i.get("password"), i.get("expect"))
        my_list.append(data)

verson = 1.0


class TestLogin(unittest.TestCase):
    def setUp(self):
        print("输入信息：")
    def tearDown(self):
        print("关闭当前页")

    @classmethod
    def setUpClass(cls):
        print("打开浏览器")
    @classmethod
    def tearDownClass(cls):
        print("关闭浏览器")

    @parameterized.expand(my_list)
    def test_login(self, username, password, expect):
        self.assertEqual(expect, login(username, password))

    @unittest.skip("不想执行1，直接跳过")
    def test_1(self):
        print("测试--111")
    @unittest.skipIf(verson >= 1, '版本大于等于1.2，不用测试')
    def test_2(self):
        print("测试--222")
    def test_3(self):
        print("测试--333")

