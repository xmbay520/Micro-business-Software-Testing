import unittest

from 软件测试.test_login_case import Test_login

suite = unittest.TestSuite()
suite.addTest(unittest.makeSuite(Test_login))

runner = unittest.TextTestRunner()
runner.run(suite)