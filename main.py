import time
import json
import logging
import tkinter as tk

### global variables ###
font = "Microsoft Yahei"
font_size = 16
root = tk.Tk()
screen_width, screen_height = root.maxsize()
label = tk.Label(root, font=(font, font_size), bg="black", fg="white")
logger = logging.getLogger("__name__")
logging.basicConfig(
  level = logging.DEBUG,
  format = "[%(levelname)s] %(asctime)s: %(message)s")

def get_ordinal(n):
  if 11 <= abs(n) % 100 and abs(n) % 100 <= 13:
    return str(n) + "th"
  suffixes = ["th", "st", "nd", "rd", "th", "th", "th", "th", "th", "th"]
  return str(n) + suffixes[abs(n) % 10]

# 从 config.json 中读取配置信息
def get_settings_from_the_config_file():
  data = {}
  try:
    with open("config.json", "r", encoding="utf-8") as f:
      data = json.load(f)
  except json.JSONDecodeError as e:
    logging.error(f"Can't analyse config.json: {e}")
    exit(1)
  except FileNotFoundError:
    logging.error("config.json doesn't exist")
    exit(1)
  logging.debug(f"data = {data}")
  font = data["font"] if "font" in data else font
  font_size = data["font-size"] if "font-size" in data else font_size
  logging.debug(f"font = {font}, font_size = {font_size}")
  label.config(font = (font, font_size))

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
