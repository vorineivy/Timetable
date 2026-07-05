import time
import json
import logging
import tkinter as tk
import datetime

### global variables ###
# Tkinter variables
font = "Microsoft Yahei"
font_size = 16
root = tk.Tk()
screen_width, screen_height = root.maxsize()
label = tk.Label(root, font=(font, font_size), bg="black", fg="white")
# logging variables
logger = logging.getLogger("__name__")
logging.basicConfig(
  level = logging.DEBUG,
  format = "[%(levelname)s] %(asctime)s: %(message)s")
# Data variables
timetable = [{}]    # A list with today's timetable
text = ""
now = datetime.datetime.now()
year, month, day = now.year, now.month, now.day
def get_weekday():
  weekdays = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]
  return weekdays[now.weekday()]
weekday = get_weekday()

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
    logging.error("Can't open config.json")
    exit(1)
  logging.debug(f"data = {data}")
  global font, font_size
  font = data["font"] if "font" in data else font
  font_size = data["font-size"] if "font-size" in data else font_size
  logging.debug(f"font = {font}, font_size = {font_size}")
  label.config(font = (font, font_size))

# 从 timetable.json 中读取课程表
def get_timetable():
  try:
    with open("timetable.json", "r", encoding="utf-8") as f:
      week_timetable = json.load(f)
      global timetable
      timetable = week_timetable[weekday] if weekday in week_timetable else [{ "No Timetable" }]
  except json.JSONDecodeError as e:
    logging.error(f"Can't analyse timetable.json: {e}")
    exit(1)
  except FileNotFoundError:
    logging.error("Can't open timetable.json")
    exit(1)
  logging.debug(f"timetable = {timetable}")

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

def last_time(cur, ed):
  # 基本思路：将小时差转为秒数，分钟差转为秒数，再计算秒差，最后转为分钟和秒的形式
  difference = 3600 * (ed[0] - cur[0]) + 60 * (ed[1] - cur[1]) - cur[2]
  min = difference // 60
  second = difference % 60
  return str(min) + "min " + str(second) + "s"
  """
  18:39:40 ~ 19:20:00
  40min 20s
  1 * 3600 = 3600
  -19 * 60 = -1140
  3600 - 1140 - 40 = 2420
  2440 // 60 = 40, 2420 % 60 = 20
  """
def text():
  now = datetime.datetime.now()
  hour, minute, second = now.hour, now.minute, now.second
  i = 0
  index = -1
  # is_break = False
  # 判断当前处在哪个课程之中
  for dict in timetable:
    # if is_break:
    #   break
    for key, value in dict.items():
      # 分别存放当前课程开始时间和结束时间
      st, ed = (value[0][0], value[0][1]), (value[1][0], value[1][1])
      if hour == st[0]:
        # 当前小时等于当前课程开始小时
        if minute >= st[1]:
          index = i
          # is_break = True
      elif st[0] <= hour and hour < ed[0]:
        # 当前小时在当前课程开始小时与当前课程结束小时之间
        index = i
        # is_break = True
      elif hour == ed[0]:
        # 当前小时等于当前课程开始小时
        if minute <= ed[1]:
          index = i
          # is_break = True

    i += 1
  # 开始生成字符串
  i = 0
  str = ""
  for dict in timetable:
    for key, value in dict.items():
      st, ed = (value[0][0], value[0][1]), (value[1][0], value[1][1])
      if i == index:
        if i != 0:
          str += " "
        str += f"★{key} 余 " + last_time([hour, minute, second], [ed[0], ed[1], 0]) + "★";
        # if i != len(timetable) - 1:
        str += " |"
      else:
        str += f"{key}"
        # if i != len(timetable) - 1:
        str += "|"
    i += 1
  # logging.debug(f"It's the {get_ordinal(index)} class now")
  return str
def update_text():
    current_time = time.strftime("%H:%M:%S")
    label.config(text = text() + " " + str(month) + "月" + str(day) + "日 " + weekday + " " + current_time)
    # 每 1000 毫秒（1秒）调用一次自己，实现自动刷新
    root.after(1000, update_text)

def main():

  get_settings_from_the_config_file()
  get_timetable()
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
