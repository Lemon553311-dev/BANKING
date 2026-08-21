import sqlite3 as sq

def init_local_db():
    with sq.connect("bank.db") as con:
        cur=con.cursor()
        cur.execute(""" CREATE TABLE IF NOT EXISTS users(
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE,
            balance DECIMAL(65,2) DEFAULT 0.00)""")
        cur.execute(""" CREATE TABLE IF NOT EXISTS txs(
            tx_id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT NOT NULL,
            receiver TEXT NOT NULL,
            amount DECIMAL(65,2) NOT NULL,
            reason TEXT)""")

def create_user(name):
    with sq.connect("bank.db") as con:
        cur=con.cursor()
        cur.execute("INSERT INTO users(name) VALUES(?)", (name,))

def balance(name):
    with sq.connect("bank.db") as con:
        cur=con.cursor()
        hi=cur.execute("SELECT balance FROM users WHERE name=(?)", (name,))
        return hi.fetchone()[0]

def transfer(sender, receiver, amount, reason):
    with sq.connect("bank.db") as con:
        cur=con.cursor()
        senderbal = balance(sender)
        if senderbal >= amount:
            cur.execute("UPDATE users SET balance = balance - ? WHERE name = ?", (amount, sender))
            cur.execute("UPDATE users SET balance = balance + ? WHERE name = ?",(amount, receiver))
            cur.execute("INSERT INTO txs(sender, receiver, amount, reason) VALUES (?, ?, ?, ?)",(sender, receiver, amount, reason))
            return "OK"
        else:
            return "BROKE ASS"