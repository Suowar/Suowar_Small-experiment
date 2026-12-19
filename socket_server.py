#s_s.py:服务端

#socket.socket([family[, type[, proto]]]) //套接字语法
# AF_UNIX: Unix 域套接字，在同一计算机上进程间建立通信的方式
# AF_INET: Internet 套接字，使用 IPv4 地址进行通信
# AF_INET6: Internet 套接字，使用 IPv6 地址进行通信

import socket as s #导入 socket 模块

s_s = s.socket(s.AF_INET, s.SOCK_STREAM) 
#创建套接字对象(有连接的TCP套接字)
host = "localhost" #获取本地主机名
port = 8080 #设置端口号
s_s.bind(( host , port)) #绑定IP地址和端口号
#bind的参数是一个元组，包含IP地址和端口号(元组的元素创建后不能修改)

s_s.listen(5) #监听连接，参数为最大连接数

s_s.setblocking(True) #设置套接字为阻塞模式
#阻塞：程序在等待I/O操作完成时会暂停执行
#非阻塞：程序在等待I/O操作完成时会继续执行其他任务
#s_s.accept():被动接受TCP客户端连接，等待连接的到来(阻塞模式)

#未完工

#2026/12/19续

while True:
    conn, addr = s_s.accept() #等待客户端连接
    print('连接地址：', addr) #打印客户端地址
    conn.send('欢迎访问服务器！'.encode()) #发送数据给客户端
    conn.close() #关闭连接
    #conn:由socket返回的新套接字对象，
    # 代表服务端与客户端建立的TCP通道