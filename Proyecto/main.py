import tkinter as tk
from ui.app_window import AppWindow

if __name__ == "__main__":
    root = tk.Tk()
    app = AppWindow(root)
    root.mainloop()