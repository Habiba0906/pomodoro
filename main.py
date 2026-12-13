import tkinter as tk

window = tk.Tk()
window.mainloop()

class Pomodoro:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro")
        self.root.geometry('500x500')

        window_w = 500
        window_h = 500
        screen_width = root.winfo_screenwidth()
        screen_height = root.winfo_screenheight()
        x = int((screen_width / 2) - (window_w / 2))
        y = int((screen_height / 2) - (window_h / 2))
        root.geometry(f"{window_w}x{window_h}+{x}+{y}")


        self.timer_running = False
        self.time_left = 25 * 60
        self.count = 0



        self.timer = tk.Label(self.root, text="")


