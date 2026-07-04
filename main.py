import tkinter as tk
import time

### User Settings ###
FONT = "Microsoft Yahei"
FONT_SIZE = 16

root = tk.Tk()

root.configure(bg="black")
root.attributes("-alpha", 0.5)
# 去边框
root.overrideredirect(True)
# 窗口置顶
root.attributes("-topmost", True)

# 关闭窗口按钮
btn_close = tk.Button(root, text="CLOSE", command=root.destroy)
btn_close.grid(row = 1, column = 2)

# 点击窗口时调整窗口位置
def on_click(event):
  if str(event.widget) == ".!button":
    return
  if root.winfo_y() <= 0:
    root.geometry(f"+{int((screen_width - root.winfo_width()) / 2)}+{int(screen_height - root.winfo_height())}")
  else:
    root.geometry(f"+{int((screen_width - root.winfo_width()) / 2)}+0")
root.bind("<Button-1>", on_click)

# 文字显示
label = tk.Label(root, font=(FONT, FONT_SIZE), bg="black", fg="white")
def update_time():
    current_time = time.strftime("%H:%M:%S")
    label.config(text = u"English | 中文 | 日本語 " + current_time)
    # 每 1000 毫秒（1秒）调用一次自己，实现自动刷新
    root.after(1000, update_time)
update_time()
label.grid(row = 1, column = 1)

# 设置窗口大小
screen_width, screen_height = root.maxsize()
# 强制让 Tkinter 更新 UI 并计算组件布局
root.update_idletasks()
root.geometry(f"+{int((screen_width - root.winfo_width()) / 2)}+0")

root.mainloop()
