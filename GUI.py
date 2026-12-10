#加入模块
import tkinter as tk #别名tk；导入 tkinter 库，之后用 tk.xxx 调用所有控件类

#创建窗口
root=tk.Tk() #

#窗口标题
root.title("主窗口") #设置窗口标题栏显示的文字

#获取窗口分辨率
a1=root.maxsize() #获取桌面分辨率
a1_1,a1_2=a1

root.geometry("%dx%d+200+200" %(a1_1*0.5,a1_2*0.5)) 

#设置是否锁定窗口缩放（1为可缩放，0为不可缩放）
root.resizable(1,1) 

#设置窗口关闭时执行的函数
def del_fun(): #定义关闭回调，点窗口右上角 × 时会调用它
    del_1=tk.Toplevel(root) #创建子窗口（提示框），父容器是 root
    del_1.title("提示") 
    del_1.geometry("200x100+400+400") 
    del_txt=tk.Label(del_1,text="是否关闭窗口？") 
    del_txt.pack() 
    choice=tk.IntVar() #创建整型变量对象，同组单选按钮共用它记录选中项
    choice.set(0) #设初值为 0，此时没有哪一项的 value 是 0，所以两个都不选中
    tk.Radiobutton(del_1,text="是",variable=choice,value=1,command=lambda: choice_1()).pack() 
    tk.Radiobutton(del_1,text="否",variable=choice,value=2,command=lambda: del_1.destroy()).pack() 

    def choice_1(): 
        if choice.get()==1: 
            root.destroy() #销毁主窗口，del_1 是它的子窗口会一起消失，程序结束



root.protocol("WM_DELETE_WINDOW",del_fun) 
#开启窗口/主循环
root.mainloop() #进入事件循环等待操作
 