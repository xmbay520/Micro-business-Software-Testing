'''
学习 testSuite、testRunner 的使用
'''
# 1、导包：unittest
import unittest

# 2、实例化（创建对象），套件对象
from 软件测试.testCase1 import TestDemo11
from 软件测试.testCase2 import TestDemo22

suite = unittest.TestSuite()

# 3、使用套件对象添加用例方法
# suite.addTest(TestDemo11('test_method1'))
# suite.addTest(TestDemo11('test_method2'))
# suite.addTest(TestDemo22('test_method1'))
# suite.addTest(TestDemo22('test_method1'))

suite.addTest(unittest.makeSuite(TestDemo11))
suite.addTest(unittest.makeSuite(TestDemo22))




# 4、实例化运行对象
runner = unittest.TextTestRunner()

# 5、使用运行对象去执行套件对象
runner.run(suite)




