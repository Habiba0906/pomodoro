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

        #self.setup_gui()
        #self.update_current_time()

        self.timer = tk.Label(self.root, text="")

    def setup_gui(self):
        title_label = tk.Label(self.root, text="pomodoro")
        title_label.pack(pady = 10)

        self.curent_time= tk.Label(self.root, text="")
        self.curent_time.pack(pady = 10)

        self.timer_label = tk.Label(self.root, text="25:00")
        self.timer_label.pack(pady = 10)

        self.count_label = tk.Label(self.root, text="Sessions: 0")
        self.count_label.pack()


