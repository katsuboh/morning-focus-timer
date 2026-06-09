import tkinter as tk
import csv
import os
from datetime import datetime
import random

FILE_NAME = "morning_log.csv"

messages = [
    "今日も進化したね！✨",
    "継続は力なり🌱",
    "未来の自分が喜んでるよ😊",
    "朝活お疲れさま！☕",
    "小さな一歩が大きな成長になる🚀",
    "GitHub10作品計画前進！🏆"
]

activity = "朝活"
minutes = 1

root = tk.Tk()
root.title("ゆるっと朝活タイマー")
root.geometry("400x600")

            
def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "activity", "minutes"])


def save_record():
    date = datetime.now().strftime("%Y-%m-%d")

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([date, activity, minutes])


def set_activity(name):
    global activity
    activity = name
    label.config(text=f"{activity} を選択中")


def countdown(seconds):
    mins = seconds // 60
    secs = seconds % 60

    timer_label.config(text=f"{mins:02}:{secs:02}")

    if seconds > 0:
        root.after(1000, countdown, seconds - 1)
        
    else:
        message = random.choice(messages)
        label.config(text=message)
        root.bell()
        save_record()
        start_button.config(state="normal")
    
def start_timer():
    global minutes
    start_button.config(state="disabled")
    minutes = int(entry.get())
    label.config(text=f"{activity}スタート！🚀")
    countdown(minutes * 60)
    
def show_history():

    if not os.path.exists(FILE_NAME):
        label.config(text="履歴がありません")
        return

    with open(FILE_NAME, "r", encoding="utf-8") as file:

        rows = file.readlines()

        history_text.delete("1.0", tk.END)

        for row in rows:
            history_text.insert(tk.END, row)
            
label = tk.Label(root, text="🌅 ゆるっと朝活タイマー", font=("Arial", 14))
label.pack(pady=15)

timer_label = tk.Label(root, text="00:00", font=("Arial", 28))
timer_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 12))
entry.insert(0, "1")
entry.pack(pady=5)

tk.Label(root, text="作業時間（分）", font=("Arial", 10)).pack()

tk.Button(root, text="Python学習", command=lambda: set_activity("Python学習")).pack(pady=3)
tk.Button(root, text="筋トレ", command=lambda: set_activity("筋トレ")).pack(pady=3)
tk.Button(root, text="読書", command=lambda: set_activity("読書")).pack(pady=3)



start_button = tk.Button(
    root,
    text="スタート",
    font=("Arial", 12),
    command=start_timer
)
start_button.pack(pady=15)

history_text = tk.Text(
    root,
    height=8,
    width=40
)

history_text.pack(pady=10)

history_button = tk.Button(
    root,
    text="履歴を見る",
    command=show_history
)

history_button.pack()
    
create_file()
root.mainloop()