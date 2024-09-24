'''
import unittest
from HTMLTestRunnerCN import HTMLTestRunner

suite = unittest.defaultTestLoader.discover('./case', 'test*.py')
file = "totalCN.html"
with open(file, 'wb') as f:
    runner = HTMLTestRunner(f, 2, '中文版测试报告', '测试人员：QA')
    runner.run(suite)

# 1、导包
import time
from selenium.webdriver.firefox.service import Service
from selenium import webdriver
# 2、实例化浏览器对象
driver_path = "C:/Users/Lenovo/AppData/Local/Programs/Python/Python310/geckodriver.exe"
service = Service(executable_path=driver_path)
driver = webdriver.Firefox(service=service)
# 3、打开网页
driver.get("http://www.baidu.com")
# 4、展示效果
time.sleep(3)
# 5、关闭页面
driver.quit()
'''
print(help('keywords'))
