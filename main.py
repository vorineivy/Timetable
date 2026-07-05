import tkinter as tk
import time

### global variables ###
font = "Microsoft Yahei"
font_size = 16
root = tk.Tk()
screen_width, screen_height = root.maxsize()
label = tk.Label(root, font=(font, font_size), bg="black", fg="white")

# 从 config.json 中读取配置信息
def get_settings_from_the_config_file():
  pass

# 进行初始配置
def config():
  root.configure(bg="black")
  root.attributes("-alpha", 0.5)
  # 去边框
  root.overrideredirect(True)
  # 窗口置顶
  root.attributes("-topmost", True)

  # 关闭窗口按钮
  btn_close = tk.Button(root, text="CLOSE", command=root.destroy)
  btn_close.grid(row = 1, column = 2)

  root.bind("<Button-1>", on_click)

# 点击窗口时调整窗口位置
def on_click(event):
  if str(event.widget) == ".!button":
    return
  if root.winfo_y() <= 0:
    root.geometry(f"+{int((screen_width - root.winfo_width()) / 2)}+{int(screen_height - root.winfo_height())}")
  else:
    root.geometry(f"+{int((screen_width - root.winfo_width()) / 2)}+0")

def update_text():
    current_time = time.strftime("%H:%M:%S")
    label.config(text = u"English | 中文 | 日本語 " + current_time)
    # 每 1000 毫秒（1秒）调用一次自己，实现自动刷新
    root.after(1000, update_text)

def main():

  get_settings_from_the_config_file()
  config()

  # 文字显示
  update_text()
  label.grid(row = 1, column = 1)

  # 设置窗口大小
  # 强制让 Tkinter 更新 UI 并计算组件布局
  root.update_idletasks()
  root.geometry(f"+{int((screen_width - root.winfo_width()) / 2)}+0")

  root.mainloop()

if __name__ == "__main__":
  main()
