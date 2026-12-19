#socker_client:客户端

import socket as s #导入 socket 模块

s_c = s.socket(s.AF_INET, s.SOCK_STREAM)
#创建套接字对象(有连接的TCP套接字)

host = "localhost" #获取本地主机名
port = 8080 #设置端口号

#2026/12/19续

s_c.connect((host, port)) #连接服务器端

print(s_c.recv(1024).decode()) #接收服务器端发送的数据
#recv()方法接收数据，参数为缓冲区大小(单位为字节)
#decode()方法将字节类型数据解码为字符串类型数据
s_c.close() #关闭套接字



