'''
代码路径   E:\project\TestEgoFramework

1、api:
           ego_api：封装12个接口地址
           __init__：导入当前模块api时，默认运行的文件
                     只要 import api，就会进行日志的初始化，使用 logging 模块来打印日志，即 logging.info("日志信息")
2、data:   没有内容
3、lib: HTMLTestRunnerCN插件
4、log: 存放测试日志
5、report: 存放测试报告（run_suite运行之后，会生成测试报告）
6、script: test_ego:测试断言
7、app.py:全局变量（url、base_url、token、code、headers）
8、run_suite.py: 生成测试报告
9、test.py: 伪代码
10、utils_01_old.py: 初始化工具（日志函数）
11、json文档：规范json文件   （Code - Reformat Code)

TODO 安装依赖文件
requests、pymysql、HTMLTestRunner

TODO 导包
import requests
import logging
import os
from logging import handlers
import unitTest
'''