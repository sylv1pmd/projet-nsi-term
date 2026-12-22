import platform
import tkinter as tk
from tkinter import ttk, messagebox, Tk, Menu

class App:

    def __init__(self, root):
        self.root = root
        self.root.title("Nom de l'application")

        print(platform.system())

        #Maximise la taille de la fenêtre
        if(platform.system() == "Windows"):
            self.root.state("zoomed")
        elif(platform.system() == "Linux"):
            w = int(self.root.winfo_screenwidth())
            h = int(self.root.winfo_screenheight())
            self.root.geometry(f"{w}x{h}+50+50")

        self.build_ui()
    
    def build_ui(self):
        self.menubar = Menu(self.root)
        self.menubar.add_command(label="S'inscire",
                                 command=lambda: print("Inscription"))
        self.menubar.add_command(label="connexion", command=lambda: print("connexion"))
        self.root.config(menu=self.menubar)




#Fait en sorte que le programme se lance aussi si on le lance à partir de ce fichier
if __name__ == "__main__":
    root = Tk()
    App(root)
    root.mainloop()