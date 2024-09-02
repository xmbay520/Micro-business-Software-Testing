import unittest

verson = 35
class TestDemo(unittest.TestCase):

    @unittest.skip("不想执行，直接跳过")
    def test_1(self):
        print("测试 1")

    @unittest.skipIf(verson >= 36, "版本大于等于36，不用测试")
    def test_2(self):
        print("测试 2")

    def test_3(self):
        print("测试 3")