import platform
import tkinter as tk
from tkinter import ttk, messagebox
from tkinter import *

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


        self.current_request_type = "Maladie"

        self.build_ui()
    


    def build_ui(self):

        #Menu navbar 
        self.menubar = Menu(self.root)
        self.menubar.add_command(label="S'inscire",
                                 command=lambda: print("Inscription"))
        self.menubar.add_command(label="Connexion", command=lambda: print("Connexion"))
        self.root.config(menu=self.menubar)

        #Frame principal
        main = ttk.Frame(self.root, padding=10)
        main.pack(fill=BOTH, expand=True)

        self.type_var = StringVar(value="Maladie")
        type_request = ttk.Combobox(main,
                                 textvariable=self.type_var,
                                 values=["Maladie", "Autres"],
                                 width=8,
                                 state="readonly")
        type_request.pack(side=LEFT, anchor="n", padx=(0, 8))

        request = ttk.Button(main, text="Request", command=lambda: print("Appelera une fonction qui gère les différentes requête") )
        request.pack(side=RIGHT,anchor="n", padx=(0,8))









#Fait en sorte que le programme se lance aussi si on le lance à partir de ce fichier
if __name__ == "__main__":
    root = Tk()
    app = App(root)
    root.mainloop()