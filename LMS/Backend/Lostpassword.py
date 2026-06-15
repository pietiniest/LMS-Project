import sqlite3 as sq
import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk, ImageFilter

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DB_PATH = PROJECT_ROOT / "Database" / "danas_database.db"
ASSET_PATH = PROJECT_ROOT/"ASSET"
bg_image = f"{ASSET_PATH}/722203769_1015932314344616_8887910658268411403_n.gif"
logo = f"{ASSET_PATH}/download (3).png"

class LostPasswordWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.create_window()
        #self.NewpasswordWindow()
    
    def create_window(self):

        self.canvas = tk.Canvas(self.root, width=200, height=280,
                                highlightthickness=0, bg="#1a0000")
        self.canvas.pack(fill="both", expand=True)

        bg = Image.open(bg_image)
        bg = bg.resize((200, 280), Image.Resampling.LANCZOS)
        bg = bg.convert("RGBA")
        bg = bg.filter(ImageFilter.GaussianBlur(2))
        self.bg_photo = ImageTk.PhotoImage(bg)
        self.bgs = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.root.title("Lost Password")
        self.root.minsize(200, 280)

        #self.label = tk.Label(self.root,text="Lost Password").pack(pady=20)
        self.label = self.canvas.create_text(100,20,text="Lost Password", font=("Arial", 16, "bold"), fill="white")

        #tk.Label(self.root,text="Enter Email:").pack(pady=15)
        self.canvas.create_text(100,60,text="Enter Email", font=("Arial", 10,), fill="white")
        self.EmailE = tk.Entry(self.root,width=20)
        self.canvas.create_window(100, 80, window=self.EmailE, anchor="center")
        #self.EmailE.pack(pady=0)

        #tk.Label(self.root,text="Enter Username:").pack(pady=5)
        self.canvas.create_text(100,110,text="Enter Username:", font=("Arial", 10,), fill="white")
        self.usernameE = tk.Entry(self.root,width=20)
        self.canvas.create_window(100, 130, window=self.usernameE, anchor="center")
        #self.usernameE.pack(pady=0)

        #tk.Label(self.root,text="Enter User_ID:").pack(pady=5)
        self.canvas.create_text(100,160,text="Enter User_ID:", font=("Arial", 10,), fill="white")
        self.useridE = tk.Entry(self.root,width=20)
        self.canvas.create_window(100, 180, window=self.useridE, anchor="center")
        #self.useridE.pack(pady=0)

        self.enterB = tk.Button(self.root,text="Enter",command=self.enter)
        #self,self.enterB.pack(pady=0)
        self.canvas.create_window(100, 240, window=self.enterB, anchor="center")

        self.root.mainloop()
    
    def enter(self):
        self.email = self.EmailE.get()
        self.name = self.usernameE.get()
        self.userid = self.useridE.get()

        if not self.email or not self.name or not self.userid:
            #self.label.config(text="Error - Fill all entries")
            self.canvas.itemconfig(self.label,text="Error - Fill all entries",font=("Arial", 10))
            return
        conn = sq.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT email, name, user_id, role FROM users WHERE email = ?",(self.email,))
        temp = cur.fetchall()

        if temp == []:
            #self.label.config(text="This account does not exist. \nplease return to create new account")
            self.canvas.itemconfig(self.label,text="This account does not exist. \nplease return to create new account",font=("Arial", 10))
            return
        
        self.role = temp[0][3]

        if self.name != temp[0][1] or self.userid != temp[0][2]:
            #self.label.config("username or user_id does not match")
            self.canvas.itemconfig(self.label,text="username or user_id\ndoes not match",font=("Arial", 10))
            return
        
        self.ClearWindow()

        self.NewpasswordWindow()
        
    def ClearWindow(self):
        for widgets in self.root.winfo_children():
            widgets.destroy()

    def NewpasswordWindow(self):

        self.canvas = tk.Canvas(self.root, width=200, height=280,
                                highlightthickness=0, bg="#1a0000")
        self.canvas.pack(fill="both", expand=True)

        bg = Image.open(bg_image)
        bg = bg.resize((200, 280), Image.Resampling.LANCZOS)
        bg = bg.convert("RGBA")
        bg = bg.filter(ImageFilter.GaussianBlur(2))
        self.bg_photo = ImageTk.PhotoImage(bg)
        self.bgs = self.canvas.create_image(0, 0, image=self.bg_photo, anchor="nw")

        self.hide = True
        
        #self.label = tk.Label(self.root,text="New Password")
        self.label =  self.canvas.create_text(100,20,text="New Password", font=("Arial", 16, "bold"), fill="white")
        #self.label.pack(pady=20)

        #tk.Label(self.root,text="Enter new password:").pack(pady=5)
        self.canvas.create_text(100,60,text="Enter new password", font=("Arial", 10,), fill="white")
        self.passE = tk.Entry(self.root,width=20,show="*")
        self.canvas.create_window(100, 80, window=self.passE, anchor="center")
        #self.passE.pack(pady=0)

        #tk.Label(self.root,text="Enter new password again:").pack(pady=5)
        self.canvas.create_text(110,120,text="Enter new password again", font=("Arial", 10,), fill="white")
        self.passE2 = tk.Entry(self.root,width=20,show="*")
        self.canvas.create_window(100, 140, window=self.passE2, anchor="center")
        #self.passE2.pack(pady=0)

        self.hiderB = tk.Button(self.root,text="Hidden",command=self.hidden)
        self.canvas.create_window(100, 210, window=self.hiderB, anchor="center")
        #self.hiderB.pack(pady=10)

        self.lastB = tk.Button(self.root,text="Enter",command=self.Final)
        self.canvas.create_window(100, 250, window=self.lastB, anchor="center")
        #self.lastB.pack(pady=10)

        self.root.mainloop(0)

    def hidden(self):
        if self.hide:
            self.hide = False
            self.hiderB.config(text="Shown")
            self.passE.config(show="")
            self.passE2.config(show="")
        else:
            self.hide = True
            self.hiderB.config(text="Hidden")
            self.passE.config(show="*")
            self.passE2.config(show="*")
    
    def Final(self):
        self.pass1 = self.passE.get()
        self.pass2 = self.passE2.get()
        if self.pass1 != self.pass2:
            #self.label.config(text="The passwords must be the same")
            self.canvas.itemconfig(self.label,text="The passwords must be the same",font=("Arial", 10))
            return
        self.saveaccount()

    def saveaccount(self):
        conn = sq.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("DELETE FROM users WHERE email = ?",(self.email,))
        cur.execute("INSERT INTO users (user_id, name, email, password, role) VALUES (?, ?, ?, ?, ?)", (self.userid,self.name,self.email,self.pass1,self.role))
        conn.commit()
        #self.label.config(text="Success!!!")
        self.canvas.itemconfig(self.label,text="Success!!!",font=("Arial", 10))
        

if __name__ == "__main__":
    LostPasswordWindow()