'''
获取第三方的测试报告
'''
# 1、导包
import unittest
from HTMLTestRunner import HTMLTestRunner

# 2、使用套件对象，加载对象并添加用例方法
suite = unittest.defaultTestLoader.discover('./case', 'test*.py')

# 3、实例化第三方的运行对象，并运行套件对象
'''
stream=sys.stdout，必填，测试报告的文件对象（with open），要用 wb 打开
verbosity=1，      可选，测试报告的详细程度，默认（1简略），2详细
title=None，       可选，测试报告的标题
description=None， 可选，描述信息（如：python的版本，pycharm的版本）
'''
file = "report1.html"
with open(file, "wb") as f:      # 打开方式加b，一定不要加 encoding
    runner = HTMLTestRunner(f, 2, '测试报告', 'python310')   # 运行对象

    # 4、运行对象执行套件，必须写在with open的缩进中
    runner.run(suite)


