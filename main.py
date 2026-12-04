"""Titik masuk aplikasi NETCHECK PRO."""
import tkinter as tk
from netcheck_app import NetCheckApp


def main():
    root = tk.Tk()
    NetCheckApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
