import unittest
from HTMLTestRunner import HTMLTestRunner

from 软件测试.testCase1 import TestDemo11
from 软件测试.testCase2 import TestDemo22

# defaultTestLoader
#    HTMLTestRunner
suite = unittest.defaultTestLoader.discover("./case", 'test*.py')
file = 'total1.html'
with open(file, 'wb') as f:
    runner = HTMLTestRunner(f, 2, '登录验证的测试报告', 'python的版本为：3.1')
    runner.run(suite)
# ====================================================================================

# TestSuite
#     TextTestRunner
suite = unittest.TestSuite()
suite.addTest(TestDemo11('test_method1'))
suite.addTest(TestDemo11('test_method2'))
suite.addTest(TestDemo22('test_method1'))
suite.addTest(TestDemo22('test_method2'))
runner = unittest.TextTestRunner()
runner.run(suite)
# ====================================================================================
# TestSuite
#    makeSuite
#    TextTestRunner
suite = unittest.TestSuite()
suite.addTest(unittest.makeSuite(TestDemo11))
suite.addTest(unittest.makeSuite(TestDemo22))
runner = unittest.TextTestRunner()
runner.run(suite)
# =====================================================================================
# TestLoader
#    TextTestRunner
suite = unittest.TestLoader().discover('case', 'test*.py')
runner = unittest.TextTestRunner()
runner.run(suite)
# ====================================================================================
# defaultTestLoader
#   HTMLTestRunner
suite = unittest.defaultTestLoader.discover('./case', 'test*.py')
file = "total2.html"
with open(file, 'wb') as f:
    runner = HTMLTestRunner(f, 2, "total2的测试报告", "python的版本为：python310")
    runner.run(suite)