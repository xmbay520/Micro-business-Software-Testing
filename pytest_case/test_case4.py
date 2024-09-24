'''
class TestDemo(object):
    def test_method1(self):
        print(1 / 0)



import pytest

version = 25
class TestDemo1(object):

    def test_method1(self):
        print("方法1-1")

    @pytest.mark.skipif(version >= 25, reason="当前版本不执行")
    def test_method2(self):
        print("方法1-2")

    def test_method3(self):
        print("方法1-3")

@pytest.mark.skipif(version >= 25, reason="当前版本不执行")
class TestDemo2(object):

    def test_method2(self):
        print("类2-方法")
'''
import unittest

class TestDemo1(unittest.TestCase):
    def test_method(self):
        print("unittest...方法")

if __name__ == '__main__':
    unittest.main()