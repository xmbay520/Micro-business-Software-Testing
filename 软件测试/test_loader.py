'''
TestLoader的使用
'''


# 1、导包
import unittest

# 2、实例化加载对象，同时添加用例
# suite = unittest.TestLoader().discover('./case', 'test*.py')
suite = unittest.defaultTestLoader.discover('case', 'test*.py')

# 3、实例化运行对象
runner = unittest.TextTestRunner()
# 4、执行
runner.run(suite)