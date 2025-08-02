# Importing libraries
import tkinter as tk
from tkinter import ttk


# Canvas class for the main window
class Canvas(ttk.Frame):
    def __init__(self, parent): # Self and parent are the parameters
        super().__init__(parent) # This initializes the parent class - (ttk.Frame)
        self.canvas = tk.Canvas(self)
        self.canvas.place(relwidth=1, relheight=1)
        self.rect = self.canvas.create_rectangle(50, 50, 100, 100, fill="#0B093E")


# Command class for the main window 
class Commands(ttk.Frame):
    def __init__(self, parent): # Self and parent are the parameters
        super().__init__(parent) # This initializes the parent class - (ttk.Frame)

        def forward_command(self):
            self.rect.move(10,0)
        def backward_command(self):
            self.rect.move(-10,0)
        def jump_command(self):
            self.rect.move(0, 50)
            self.rect.move(0, -50)

        self.heading = ttk.Label(self, text="Commands", font=("Segoe UI",30,"bold"), background="#0B093E", foreground="white")
        self.heading.place(anchor="w", relx=0.05, rely=0.05)
        self.forward_button = tk.Button(self, text="Forward", command=forward_command, font=("Segoe UI",20,"bold"), background="#0B093E", foreground="white")
        self.forward_button.place(anchor="w",relx=0.05,rely=0.25)
        self.backward_button = tk.Button(self, text="Backward", command=backward_command, font=("Segoe UI",20,"bold"), background="#0B093E", foreground="white")
        self.backward_button.place(anchor="w",relx=0.05, rely=0.45)
        self.jump_button = tk.Button(self, text="Jump", command=jump_command, font=("Segoe UI",20,"bold"), background="#0B093E", foreground="white")
        self.jump_button.place(anchor="w",relx=0.05, rely=0.55)


# The main class
class App(tk.Tk): # tk.Tk makes the app inherit a tkinter window style
    def __init__(self): # This initializes the class and self is the instance(specific object created from a class)
        super().__init__() # This initializes the parent class - (tk.Tk)
        self.title("Robby")
        self.geometry("500x500")
        self.configure(bg="#0B093E")   
        command = Commands(self) # Self is the instance that tells the Appearance class where to be located
        command.place(relwidth=0.2, relheight=1) # Adds the appearance frame to the app window
        canvas1 = Canvas(self)
        canvas1.place(rely=0.2, relx=0.2, relwidth=0.8, relheight=1)



app = App() # A variable that contains the App class
app.mainloop() # This starts the main loop of the code allowing it to run and respond to events