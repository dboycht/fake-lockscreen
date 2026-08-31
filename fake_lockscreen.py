import tkinter as tk
import sys


def unlock(event=None):
    root.destroy()
    sys.exit(0)


root = tk.Tk()
root.title("")
root.configure(background="black")

# 全屏显示，覆盖任务栏
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)

# 隐藏鼠标指针
root.config(cursor="none")

# 禁止通过窗口管理器关闭（标题栏 X / Alt+F4）
root.protocol("WM_DELETE_WINDOW", lambda: None)
root.bind("<Alt-F4>", lambda e: "break")

# 回车键退出（主键盘和小键盘回车都支持）
root.bind("<Return>", unlock)
root.bind("<KP_Enter>", unlock)

# 点击鼠标也退出（可选，删除下面两行即可禁掉）
root.bind("<Button-1>", unlock)

root.mainloop()
