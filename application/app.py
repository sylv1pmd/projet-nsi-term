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

        #Frame principal définition et configuration (actuellement 2 row, 1 column)
        main = tk.Frame()
        main.pack(fill=BOTH, expand=True)
        main.columnconfigure(0, weight=1)
        main.rowconfigure(0, weight=1)
        main.rowconfigure(1, weight=1)

        #Request frame
        self.request_frame = tk.Frame(main, bg = "red")
        self.request_frame.grid(column=0, row=0, sticky="nsew")
        self.request_frame.rowconfigure(0, weight=1)
        self.request_frame.columnconfigure(0, weight=1)
        self.request_frame.columnconfigure(1, weight=1)
        self.request_frame.columnconfigure(2, weight=1)

        self.type_var = StringVar(value="Maladie")
        type_request = ttk.Combobox(main,
                                 textvariable=self.type_var,
                                 values=["Maladie", "Autres"],
                                 width=8,
                                 state="readonly")
        type_request.grid(column=0, row= 0, sticky="nw", padx=10, pady=10)

        #A chaque fois qu'on change self.type_var on execute une action
        type_request.bind("<<ComboboxSelected>>", lambda event: self.update_frame_content(self.request_frame))

        self.test_label = ttk.Label(self.request_frame, text=self.type_var.get())
        self.test_label.grid(column=1, row=0)

        #Bouton qui exécutera la requête
        self.request = ttk.Button(self.request_frame, text="Request", command=lambda: print("Appelera une fonction qui gère les différentes requête") )
        self.request.grid(column=2, row = 0, sticky="se", padx=20, pady=20)


        #Frame de réponse, la dernière colonne contiendra un graphique
        self.response_frame = tk.Frame(main, bg="blue")
        self.response_frame.grid(column=0, row=1, sticky="nsew")
        self.response_frame.columnconfigure(0, weight=1)
        self.response_frame.columnconfigure(1, weight=1)
        self.response_frame.columnconfigure(2, weight=1)



        response_label = ttk.Label(self.response_frame, text="Résultat :")
        response_label.grid(column=0, row=0, sticky="nw", padx=10, pady=10)

    def clear_frame(self, frame):
        for widget in frame.winfo_children():
            widget.destroy()

    def update_frame_content(self, frame):
        self.clear_frame(frame)

        if(self.type_var.get() == "Maladie"):
            self.maladie_request()

        self.test_label = ttk.Label(self.request_frame, text=self.type_var.get())
        self.test_label.grid(column=1, row=0)

        self.request = ttk.Button(self.request_frame, text="Request", command=lambda: print("Appelera une fonction qui gère les différentes requête") )
        self.request.grid(column=2, row = 0, sticky="se", padx=20, pady=20)

    def maladie_request(self):
        #Code pour l'update de maladie
        pass



#Fait en sorte que le programme se lance aussi si on le lance à partir de ce fichier
if __name__ == "__main__":
    root = Tk()
    app = App(root)
    root.mainloop()