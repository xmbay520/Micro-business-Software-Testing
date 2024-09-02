import unittest
from HTMLTestRunnerCN import HTMLTestRunner

suite = unittest.defaultTestLoader.discover('./case', 'test*.py')
file = "totalCN.html"
with open(file, 'wb') as f:
    runner = HTMLTestRunner(f, 2, '中文版测试报告', '测试人员：QA')
    runner.run(suite)