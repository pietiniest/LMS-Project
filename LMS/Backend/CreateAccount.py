import sqlite3 as sq
import tkinter as tk
from tkinter import ttk
import smtplib
import socket
from pathlib import Path
import random
from PIL import Image, ImageTk, ImageFilter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DB_PATH = PROJECT_ROOT / "Database" / "danas_database.db"
ASSET_PATH = PROJECT_ROOT/"ASSET"
bg_image = f"{ASSET_PATH}/722203769_1015932314344616_8887910658268411403_n.gif"
logo = f"{ASSET_PATH}/download (3).png"
domains = ["gmail.com","googlemail.com","outlook.com","hotmail.com","yahoo.com","aol.com","proton.me","protonmail.com","zohomail.com"]
roles = ["Student","Faculty"]

class create_email_window:

    def __init__(self,root):
        self.root = root
        self.role = tk.BooleanVar
        self.window()

    def window(self):

        self.canvas = tk.Canvas(self.root, width=330, height=460,
                                highlightthickness=0, bg="#1a0000")
        self.canvas.pack(fill="both", expand=True)

        bg = Image.open(bg_image)
        bg = bg.resize((330,460), Image.Resampling.LANCZOS)
        bg = bg.convert("RGBA")
        bg = bg.filter(ImageFilter.GaussianBlur(2))
        self.bg_photo = ImageTk.PhotoImage(bg)
        self.bgs = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")
        
        self.root.minsize(330,460)
        self.root.title("Create Account")

        #self.Label = tk.Label(self.root,text="Create Account")
        self.Label = self.canvas.create_text(165,30,text="Create Account", font=("Arial", 16, "bold"), fill="white")
        #self.Label.pack(pady=30)

        #tk.Label(self.root,text="Enter Email").pack(pady=5)
        self.canvas.create_text(165,60,text="Enter Email", font=("Arial", 10), fill="white")
        self.emailE = tk.Entry(self.root,width=30)
        self.canvas.create_window(165, 75, window=self.emailE, anchor="center")
        #self.emailE.pack(pady=0)

        #tk.Label(self.root,text="Enter Username").pack(pady=5)
        self.canvas.create_text(165,120,text="Enter Username", font=("Arial", 10), fill="white")
        self.usernameE = tk.Entry(self.root,width=30)
        self.canvas.create_window(165, 135, window=self.usernameE, anchor="center")
        #self.usernameE.pack(pady=0)


        #tk.Label(self.root,text="Enter User_ID").pack(pady=5)
        self.canvas.create_text(165,180,text="Enter User_ID", font=("Arial", 10), fill="white")
        self.user_idE = tk.Entry(self.root,width=30)
        self.canvas.create_window(165, 195, window=self.user_idE, anchor="center")
        #self.user_idE.pack(pady=0)

        #tk.Label(self.root,text="Enter Password").pack(pady=5)
        self.canvas.create_text(165,240,text="Enter Password", font=("Arial", 10), fill="white")
        self.passwordE = tk.Entry(self.root,width=30,show="*")
        self.canvas.create_window(165, 255, window=self.passwordE, anchor="center")
        #self.passwordE.pack(pady=0)

        #tk.Label(self.root,text="Enter Password Again").pack(pady=5)
        self.canvas.create_text(165,300,text="Enter Password Again", font=("Arial", 10), fill="white")
        self.passwordEC = tk.Entry(self.root,width=30,show="*")
        self.canvas.create_window(165, 315, window=self.passwordEC, anchor="center")
        #self.passwordEC.pack(pady=0)



        #self.label2 = tk.Label(self.root,text="You are a ________")
        #self.facultyB =  tk.Button(text="Faculty",command=self.facultyC)
        #self.studentB =  tk.Button(text="Student",command=self.studentC)
        #self.label2.pack(pady=5)
        #self.facultyB.pack(pady=0)
        #self.studentB.pack(pady=0)
        self.roleR = ttk.Combobox(self.root, values=roles, state="readonly")
        self.roleR.current(0)
        self.roleR.bind("<<ComboboxSelected>>",self.roleselect)
        self.canvas.create_window(165, 355, window=self.roleR, anchor="center")


        self.enterButton = tk.Button(text="Enter",command=self.Entry_Enter)
        self.canvas.create_window(165, 385, window=self.enterButton, anchor="center")
        #self.enterButton.pack(pady = 4)

        self.root.mainloop()
    
    def roleselect(self,event=None):
        self.role = self.roleR.get()

    
    def check_email(self,email):
        try:
            name,domain = email.split("@")
        except ValueError:
            return False, "Email is not a proper Email format"
        
        if domain not in domains:
            return False, "Email is not a proper Email format"
        
        conn = sq.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT email from users WHERE email = ?",(email,))
        if email in cur.fetchall():
            return False, "Email already exists"   
            conn.commit()
        conn.commit()

        return True,""

    def create_account(self,data):
        conn = sq.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("INSERT INTO users (user_id, name, email, password, role) VALUES (?, ?, ?, ?, ?)", (data["user_id"], data["name"], data["email"], data["password"], data["role"]))
        conn.commit()

    def Entry_Enter(self):
        global email, username, password
        email = self.emailE.get()
        user_id = self.user_idE.get()
        username = self.usernameE.get()
        password = self.passwordE.get()
        passwordc = self.passwordEC.get()
        if not email or not username or not password or not (self.role == "Faculty" or self.role == "Student"):
            #self.Label.config(text="Error - Complete all entry")
            self.canvas.itemconfig(self.Label,text="Error - Complete all entry",font=("Arial", 10))
            return
        elif password != passwordc:
            #self.Label.config(text="Check if the passwords are the same")
            self.canvas.itemconfig(self.Label,text="Check if the passwords are the same",font=("Arial", 10))
            return

        mailcheck = self.check_email(email)
        if not mailcheck[0]:
            #self.Label.config(text=mailcheck[1])
            self.canvas.itemconfig(self.Label,text=mailcheck[1],font=("Arial", 10))
            return
        
        conn = sq.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT email, name, user_id, role FROM users WHERE email = ?",(email,))
        temp = cur.fetchall()

        if temp != []:
            #self.Label.config(text="This account already exists")
            self.canvas.itemconfig(self.Label,text="This account already exists",font=("Arial", 10))
            return
        
        cur.execute("SELECT email, name, user_id, role FROM users WHERE user_id = ?",(user_id,))
        temp = cur.fetchall()

        if temp != []:
            #self.Label.config(text="This account already exists")
            self.canvas.itemconfig(self.Label,text="This User ID\nis already being used",font=("Arial", 10))
            return
        
        conn.commit()
        
        self.create_account({"user_id":user_id, "name":username, "email":email, "password":password, "role":self.role})
        
        #self.Label.config(text="Success")
        self.canvas.itemconfig(self.Label,text="Success",font=("Arial", 10))

    #def facultyC(self):
        #self.role = "Faculty"
        #self.label2.config(text="You are a Faculty")

    #def studentC(self):
        #self.role = "Student"
        #self.label2.config(text="You are a Student")

if __name__ == "__main__":
    create_email_window()