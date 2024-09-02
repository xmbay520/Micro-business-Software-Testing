'''
微信小程序通讯架构图：

    WXML + WXSS               -小程序-               JavaScript

         |                                              |
                                                                               |
       渲染层                                          逻辑层                    |
                                                                              |
      WebView                                        JsCore                微信客户端
                                                                              |
         ||                                            ||                     |
                                                                              |
      [                       Native                           ]              |          Native：手机的内部工具，相当于浏览器
                                ||
                HTTPS Request   ||   Web Socket
                                ||
                            第三方服务器
'''