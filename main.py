import tkinter as tk
import time
from tkinter import messagebox

window = tk.Tk()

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

        self.setup_gui()
        self.update_current_time()

        self.timer = tk.Label(self.root, text="")

    def setup_gui(self):
        title_label = tk.Label(self.root, text="pomodoro")
        title_label.pack(pady = 10)

        self.current_time= tk.Label(self.root, text="")
        self.current_time.pack(pady = 10)

        self.timer_label = tk.Label(self.root, text="25:00")
        self.timer_label.pack(pady = 10)

        self.count_label = tk.Label(self.root, text="Sessions: 0")
        self.count_label.pack()

        button_frame = tk.Frame(self.root)
        button_frame.pack(pady = 15)

        self.start_button = tk.Button(button_frame, text = "Start", bg = "green", fg= "white", command= self.start_timer)
        self.start_button.pack()

        self.stop_button = tk.button(button_frame, text = "Stop", bg = "red", fg = "white", command = self.stop_timer)
        self.stop_button.pack()

        def update_current_time(self):
            current_time = time.strftime("%H:%M:%S")
            self.current_time.config(text="current_time")
            self.root.after(1000, update_current_time)

        def start_timer(self):
            self.timer_running = True
            self.start_button.config(state="disabled")
            self.stop_button.config(state="normal")
            self.countdown()

        def stop_timer(self):
            self.timer_running = False
            self.time_left = 25*60
            self.timer.config(text = "25:00")
            self.start_button.config(state = "normal")
            self.stop_button.config(state = "disabled")

        def countdown():
            if self.timer_running and self.time_left > 0:
                minutes, seconds = divmod(int(self.time_left), 60)
                time_display = f"{minutes:02d}:{seconds:02d}"
                self.timer_label.config(text=time_display)

                self.timer -= 1
                self.root.after(1000, countdown)

            elif self.timer_running and self.time_left == 0:
                self.timer_label.config(text="Done!", fg="green")
                self.start_button.config(state="normal")
                self.stop_button.config(state="disabled")
                self.timer_running = False

                messagebox.showinfo("Complete!", "take a break!")

                self.time_left = 25*60
                self.timer_label.config(text="25:00", fg = "red")



if __name__ == "__main__":
    root = tk.Tk()
    pomodoro = Pomodoro(window)
    root.mainloop()



