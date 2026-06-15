import sqlite3 as sq
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DB_PATH = PROJECT_ROOT / "Database" / "danas_database.db"

def aa():
    conn = sq.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
                        user_id TEXT PRIMARY KEY, 
                        name TEXT NOT NULL,
                        email TEXT NOT NULL UNIQUE, 
                        password TEXT NOT NULL, 
                        role TEXT NOT NULL)''')
    
    conn.commit()

def ee(a):
    conn = sq.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''INSERT INTO users (user_id,name,email,password,role)  VALUES (?,?,?,?,?)''',(a[0],a[1],a[2],a[3],a[4],))
    
    conn.commit()

def ii():
    conn = sq.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * from users")
    print(cursor.fetchall())

    conn.commit()


#aa()
#ee(("1234","cha","@gmail.com","123","Student"))
ii()