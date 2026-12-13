import tkinter as tk

window = tk.Tk()
window.mainloop()

class Pomodoro:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro")
        self.root.geometry('500x500')


