import tkinter as tk
from tkinter import messagebox
import sqlite3
import hashlib

conn = sqlite3.connect("users.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    login TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL
)
""")
conn.commit()


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register():
    login = entry_reg_login.get()
    password = entry_reg_password.get()

    if not login or not password:
        messagebox.showerror("Ошибка", "Заполните все поля!")
        return

    hashed = hash_password(password)

    try:
        cursor.execute("INSERT INTO users (login, password) VALUES (?, ?)", (login, hashed))
        conn.commit()
        messagebox.showinfo("Успех", "Регистрация успешна!")
        show_login()
    except sqlite3.IntegrityError:
        messagebox.showerror("Ошибка", "Пользователь уже существует!")

def login():
    login = entry_login.get()
    password = entry_password.get()

    hashed = hash_password(password)

    cursor.execute("SELECT * FROM users WHERE login=? AND password=?", (login, hashed))
    user = cursor.fetchone()

    if user:
        show_dashboard(login)
    else:
        messagebox.showerror("Ошибка", "Неверный логин или пароль!")

def clear_window():
    for widget in root.winfo_children():
        widget.destroy()


def show_login():
    clear_window()

    tk.Label(root, text="Авторизация", font=("Arial", 16)).pack(pady=10)

    global entry_login, entry_password
    tk.Label(root, text="Логин").pack()
    entry_login = tk.Entry(root)
    entry_login.pack()

    tk.Label(root, text="Пароль").pack()
    entry_password = tk.Entry(root, show="*")
    entry_password.pack()

    tk.Button(root, text="Войти", command=login).pack(pady=5)
    tk.Button(root, text="Перейти к регистрации", command=show_register).pack()


def show_register():
    clear_window()

    tk.Label(root, text="Регистрация", font=("Arial", 16)).pack(pady=10)

    global entry_reg_login, entry_reg_password
    tk.Label(root, text="Логин").pack()
    entry_reg_login = tk.Entry(root)
    entry_reg_login.pack()

    tk.Label(root, text="Пароль").pack()
    entry_reg_password = tk.Entry(root, show="*")
    entry_reg_password.pack()

    tk.Button(root, text="Зарегистрироваться", command=register).pack(pady=5)
    tk.Button(root, text="Назад к входу", command=show_login).pack()


def show_dashboard(username):
    clear_window()

    tk.Label(root, text="Личный кабинет", font=("Arial", 16)).pack(pady=10)
    tk.Label(root, text=f"Добро пожаловать, {username}!").pack(pady=10)

    tk.Button(root, text="Выйти", command=show_login).pack(pady=5)

root = tk.Tk()
root.title("Система авторизации")
root.geometry("300x300")

show_login()

root.mainloop()
