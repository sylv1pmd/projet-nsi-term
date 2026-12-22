import platform
import tkinter as tk
from tkinter import ttk, messagebox

class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Nom de l'application")

        print(platform.system())

        if(platform.system() == "Windows"):
            self.root.state("zoomed")
        elif(platform.system() == "Linux"):
            try:
                self.root.attributes("-zoomed", True)
            except tk.TclError:
                w = self.root.winfo_screenwidth()
                h = self.root.winfo_screenheight()
                self.root.geometry(f"{w}x{h}+0+0")