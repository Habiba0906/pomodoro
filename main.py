import tkinter as tk

window = tk.Tk()
window.mainloop()

class Pomodoro:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro")
        self.root.geometry('500x500')

        self.timer_running = False
        self.time_left = 25 * 60
        self.count = 0

        self.timer = tk.Label(self.root, text="")


