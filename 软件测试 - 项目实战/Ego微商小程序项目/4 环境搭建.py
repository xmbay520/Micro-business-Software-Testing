'''
注：主要是用 windows + Apache + MySQL|+ Php


1、注册微信小程序公众号
2、安装 xampp
3、使用 xampp 搭建 ego 微商项目服务端
      ① 将 ego 后端源代码复制到 xampp 的 htdocs 目录
      ② 修改 数据库 配置：
                     修改数据库配置文件：在 xampp 中，MySQL - Config - my.ini (两个port=3307）   - 因为还装了phpstudy，避免起冲突，程序无法正常运行
                     启动数据库： 在 xampp 中，MySQL - Start（可以看见port修改为3307）
                     使用navicat连接到数据库
                     执行ego.sql文件：Navicat - 选中连接 - 右键（运行SQL文件）
      ③ 修改 apache 配置：
                        http协议端口： 修改 httpd.conf 中的 Listen 13140
                        https协议端口：修改 /conf/extra/httpd-ssl.conf 中的 Listen 4443
                        启动：xampp - Apache - Start（可以看见port修改为：4443，13140）
                        在浏览器输入：localhost:13140（看见xampp的介绍，说明apache配置成功）
      ④ 修改服务端 DNS 解析：
                         修改 hosts 文件 （增加一行：127.0.0.1 www.myego.com）  ipconfig
                         位置：C:/windows/system32/drivers/etc/hosts
                         （如无法修改：cmd - 以管理员身份打开 - notepad C:\Windows\System32\drivers\etc\HOSTS - 修改并保存

                         虚拟主机：     修改 xampp 目录中， apache 目录下 /conf/extra/httpd-vhost.conf
                                         <VirtualHost *:80> DocumentRoot "D:\xampp\htdocs\egoser\public" ServerName www.myego.com </VirtualHost>
                                         <VirtualHost *:80> DocumentRoot "D:\xampp\htdocs" ServerName localhost </VirtualHost>
                         重启apache:xampp - Apache - Start
                        在浏览器输入：www.myego.com:13140（看见xampp的介绍，说明apache配置成功）
      ⑤ 修改 ego 微商项目中的配置：
                              连接数据库的配置：              修改 ego/application/database.php
                              修改服务端的入口URL：           修改 ego/public/cms/js/comom.js        （g_restURL:'http://e.cn:13140/api/vi/'）
                              增加微信 APPID 和 APPSecret：  修改 ego/application/extra/wx.php      （让服务端和微信平台正常通信）
                              图片配置：                     修改 ego/application/extra/setting.php （'img_prefix'=>'http://e.cn:13140/images'
                                                                                                   'token_expire_in'=>7200）
      ⑥ 代码部署成功：启动 apache 和 数据库，在浏览器输入 localhost/ego/public
         数据库配置成功：e.cn/api/v1/banner/1
4、使用微信小程序开发者搭建 ego 商城客户端：
      ① 安装微信小程序开发者工具
      ② 导入 ego 微信小程序前端代码
      ③ 配置不校验合法域名
      ④ 配置微信小程序的 utils/config.js              （URL的配置需要和后端代码中的 common.js的g_restURL一致）
      ⑤ 配置 ego 微商前端项目的 project.config.json    （配置APPID）
      ⑥ 修改客户端DNS解析文件hosts
      ⑦ 编译启动 ego 微商小程序客户端代码
5、验证和总结
'''