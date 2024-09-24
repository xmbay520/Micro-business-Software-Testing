'''
公共方法模块：习惯命名 utils
'''
from time import sleep

from selenium import webdriver
from selenium.webdriver.firefox.service import Service


class DriverUtil(object):
    '''浏览器对象管理类'''
    # 说明：对象变量只需要在类定义内部使用，因此定义为私有
    __driver = None   # 浏览器对象变量初始化状态

    @classmethod
    def get_driver(cls):
        '''获取浏览器对象方法'''
        # 说明：为了防止同一测试过程中，调用获取浏览器对象方法时，都会创建一个新的浏览器对象，因此有必要先判断对象是否存在，不存在是再创建

        if cls.__driver is None:     # 判断 driver 是否存在，不存在则创建，存在则直接返回 driver
            cls.__driver_path = "C:/Users/Lenovo/AppData/Local/Programs/Python/Python310/geckodriver.exe"
            service = Service(executable_path=cls.__driver_path)
            cls.__driver = webdriver.Firefox(service=service)
            cls.__driver.get("https://hmshop-test.itheima.net/")
            cls.__driver.maximize_window()    # 最大化窗口
            cls.__driver.implicitly_wait(10)  # 隐式等待
        return cls.__driver

    @classmethod
    def quite_driver(cls):
        '''退出浏览器对象方法'''
        # 必须保证浏览器对象 driver 存在，才能执行退出操作
        if cls.__driver:    # 等价于： if self.driver is not None:
            sleep(2)
            cls.__driver.quit()
            cls.__driver = None   # 保险手段：移除对象后，保留对象变量，以备下一次使用

if __name__ == '__main__':
    # my_driver = DriverUtil()
    # my_driver.get_driver()
    # sleep(2)
    # my_driver.quite_driver()
    # 说明：定义为类方法，可以直接由类对象调用，省略实例化对象步骤
    DriverUtil.get_driver()     # 获取浏览器对象
    sleep(2)
    DriverUtil.quite_driver()   # 退出浏览器对象