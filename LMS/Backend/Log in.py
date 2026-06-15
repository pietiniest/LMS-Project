import tkinter as tk
import sys
from CreateAccount import create_email_window
from  Lostpassword import LostPasswordWindow
import sqlite3 as sq
from pathlib import Path
from PIL import Image, ImageTk, ImageFilter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DB_PATH = PROJECT_ROOT / "Database" / "danas_database.db"
ASSET_PATH = PROJECT_ROOT/"ASSET"
bg_image = f"{ASSET_PATH}/718250626_1387427436547777_8895194253280735798_n.jpg"
logo = f"{ASSET_PATH}/download (3).png"

class Log_In_Window:
    def __init__(self,root):
        self.root = root

        self.canvas = tk.Canvas(self.root, width=400, height=500,
                                highlightthickness=0, bg="#1a0000")
        self.canvas.pack(fill="both", expand=True)

        bg = Image.open(bg_image)
        self.logo = Image.open(logo)
        self.logo = self.logo.resize((90,90), Image.Resampling.LANCZOS)
        self.logo = self.logo.convert("RGBA")
        self.logo = ImageTk.PhotoImage(self.logo)
        bg = bg.resize((1000,460), Image.Resampling.LANCZOS)
        bg = bg.convert("RGBA")
        bg = bg.filter(ImageFilter.GaussianBlur(2))
        self.bg_photo = ImageTk.PhotoImage(bg)
        self.logo = self.canvas.create_image(10, 10, image=self.logo,anchor="nw")
        self.bgs = self.canvas.create_image(-550, 0, image=self.bg_photo, anchor="nw")
        
        self.root.minsize(400,500)
        
        #self.Label = tk.Label(self.root, text="Log-In")
        #self.Label.pack(pady=10)
        self.Label = self.canvas.create_text(200,200,text="Log-In", font=("Arial", 16, "bold"), fill="white")

        #tk.Label(self.root,text="Username").pack(pady=5)
        self.canvas.create_text(200,240,text="Enter Username", font=("Arial", 10), fill="white")
        self.usernameE = tk.Entry(self.root,width=20,)
        self.canvas.create_window(200, 255, window=self.usernameE, anchor="center")
        #self.usernameE.pack(pady=0)

        #tk.Label(self.root,text="Email").pack(pady=5)
        self.canvas.create_text(200,300,text="Enter Email", font=("Arial", 10), fill="white")
        self.emailE = tk.Entry(self.root,width=20,)
        self.canvas.create_window(200, 315, window=self.emailE, anchor="center")
        #self.emailE.pack(pady=0)

        #tk.Label(self.root,text="Password").pack(pady=5)
        self.canvas.create_text(200,360,text="Enter Password", font=("Arial", 10), fill="white")
        self.passwordE = tk.Entry(self.root,width=20,show="*")
        self.canvas.create_window(200, 375, window=self.passwordE, anchor="center")
        #self.passwordE.pack(pady=0)

        self.facultyB = tk.Button(self.root,text="Faculty",command=self.check_faculty)
        self.canvas.create_window(150, 420, window=self.facultyB, anchor="center")
        #self.facultyB.pack(pady=5)

        self.studentB = tk.Button(self.root,text="Student",command=self.check_student)
        self.canvas.create_window(250, 420, window=self.studentB, anchor="center")
        #self.studentB.pack(pady=5)

        self.forgetB = tk.Button(self.root,text="Forgot Password?",command=self.password_forget)
        self.canvas.create_window(250, 475, window=self.forgetB, anchor="center")

        self.newB = tk.Button(self.root,text="Create Account?",command=self.new_account)
        self.canvas.create_window(150, 475, window=self.newB, anchor="center")

        self.root.mainloop()
    
    def password_forget(self):
        pass

    def new_account(self):
        pass

    def check_student(self):
        check = self.get_email()
        if not check[0]:
            self.Label.config(text=f"Error - {check[1]}")
        else:
            if check[1] == "Student":
                #self.Label.config(text="Success")
                self.canvas.itemconfig(self.Label,text="Success",font=("Arial", 10))
            else:
                #self.Label.config(text="Error - You are not a student")
                self.canvas.itemconfig(self.Label,text="Error - You are not a student",font=("Arial", 10))

    def check_faculty(self):
        check = self.get_email()
        if not check[0]:
            self.Label.config(text=f"Error - {check[1]}")
        else:
            if check[1] == "Faculty":
                #self.Label.config(text="Success")
                self.canvas.itemconfig(self.Label,text="Success",font=("Arial", 10))
            else:
                #self.Label.config(text="Error - You are not a faculty staff")
                self.canvas.itemconfig(self.Label,text="Error - You are not a faculty staff",font=("Arial", 10))

    def get_email(self):
        name = self.usernameE.get()
        email = self.emailE.get()
        password = self.passwordE.get()

        if not name or not email or not password:
            print("Please enter all Entries")
            return (False, "Please enter all Entries")
        
        conn = sq.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * from users WHERE email = ?",(email,))
        exists = cur.fetchone()
        print(exists)

        conn.commit()

        if not exists: return (False, "Incorrect email name or password")

        if exists[1] != name or exists[2] != email or exists[3] != password:
            return (False, "Incorrect email name or password")
        return (True, exists[4])

if __name__ == "__main__":
    root = tk.Tk()
    Log_In_Window(root)