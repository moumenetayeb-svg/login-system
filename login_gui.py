# login_gui.py

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import re
import bcrypt

USERS_FILE = "users.json"

def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    # إنشاء حساب افتراضي (كلمة المرور مشفرة)
    admin_pwd = bcrypt.hashpw("12345678".encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    default = {
        "admin": {
            "email": "moumene.tayeb@cuniv-tindouf.dz",
            "password": admin_pwd
        }
    }
    save_users(default)
    return default

def save_users(users):
    # تأكد من أن كلمات المرور مشفرة كـ String
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

def is_valid_email(email):
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return re.match(pattern, email) is not None

def verify_password(plain_password, hashed_password):
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))

def hash_password(plain_password):
    return bcrypt.hashpw(plain_password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

class LoginApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🔐 نظام تسجيل الدخول الآمن")
        self.root.geometry("420x500")
        self.root.resizable(False, False)
        self.users = load_users()

        self.root.option_add("*Font", "Arial 10")

        title_label = tk.Label(
            root,
            text="مرحبًا بك في نظام الدخول",
            font=("Arial", 16, "bold"),
            fg="#2c3e50",
            pady=15
        )
        title_label.pack()

        note = tk.Label(
            root,
            text="اسم المستخدم + البريد الإلكتروني + كلمة المرور",
            fg="#7f8c8d",
            font=("Arial", 9)
        )
        note.pack()

        input_frame = tk.Frame(root, padx=25, pady=10)
        input_frame.pack(fill="x", pady=10)

        tk.Label(input_frame, text="اسم المستخدم:", anchor="w").pack(fill="x", pady=(10, 0))
        self.username_entry = ttk.Entry(input_frame, font=("Arial", 10))
        self.username_entry.pack(fill="x", pady=(0, 10))

        tk.Label(input_frame, text="البريد الإلكتروني:", anchor="w").pack(fill="x")
        self.email_entry = ttk.Entry(input_frame, font=("Arial", 10))
        self.email_entry.pack(fill="x", pady=(0, 10))

        tk.Label(input_frame, text="كلمة المرور:", anchor="w").pack(fill="x")
        self.password_entry = ttk.Entry(input_frame, font=("Arial", 10), show="●")
        self.password_entry.pack(fill="x", pady=(0, 10))

        # زر "نسيت كلمة المرور"
        forgot_btn = tk.Button(
            input_frame,
            text="نسيت كلمة المرور؟",
            command=self.forgot_password_window,
            fg="#3498db",
            relief="flat",
            cursor="hand2"
        )
        forgot_btn.pack(anchor="e", pady=(0, 20))

        btn_frame = tk.Frame(root)
        btn_frame.pack(pady=10)

        self.login_btn = tk.Button(
            btn_frame,
            text="🔐 تسجيل الدخول",
            command=self.login,
            bg="#3498db",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            relief="flat",
            padx=10,
            pady=5
        )
        self.login_btn.pack(side="left", padx=10)

        self.signup_btn = tk.Button(
            btn_frame,
            text="➕ إنشاء حساب",
            command=self.signup_window,
            bg="#2ecc71",
            fg="white",
            font=("Arial", 10, "bold"),
            width=15,
            relief="flat",
            padx=10,
            pady=5
        )
        self.signup_btn.pack(side="left", padx=10)

        footer = tk.Label(
            root,
            text="© 2025 | كلمات المرور مشفرة بأمان",
            font=("Arial", 8),
            fg="#95a5a6",
            pady=10
        )
        footer.pack(side="bottom")

    def login(self):
        username = self.username_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        if not username or not email or not password:
            messagebox.showwarning("⚠️ تحذير", "يجب ملء جميع الحقول!")
            return

        if username in self.users:
            user_data = self.users[username]
            if isinstance(user_data, dict):
                stored_email = user_data.get("email", "")
                stored_hash = user_data.get("password", "")
                if stored_email == email and verify_password(password, stored_hash):
                    messagebox.showinfo("✅ نجاح", f"مرحبًا بك، {username}!")
                    return
            messagebox.showerror("❌ خطأ", "بيانات الدخول غير صحيحة.")
        else:
            messagebox.showerror("❌ خطأ", "اسم المستخدم غير موجود!")

    def signup_window(self):
        win = tk.Toplevel(self.root)
        win.title("➕ إنشاء حساب جديد")
        win.geometry("360x320")
        win.resizable(False, False)

        tk.Label(win, text="اسم المستخدم:", anchor="w", font=("Arial", 10)).pack(fill="x", padx=20, pady=(10, 0))
        user_entry = ttk.Entry(win, font=("Arial", 10))
        user_entry.pack(padx=20, pady=(0, 10), fill="x")

        tk.Label(win, text="البريد الإلكتروني:", anchor="w", font=("Arial", 10)).pack(fill="x", padx=20, pady=(10, 0))
        email_entry = ttk.Entry(win, font=("Arial", 10))
        email_entry.pack(padx=20, pady=(0, 10), fill="x")

        tk.Label(win, text="كلمة المرور:", anchor="w", font=("Arial", 10)).pack(fill="x", padx=20, pady=(10, 0))
        pwd_entry = ttk.Entry(win, font=("Arial", 10), show="●")
        pwd_entry.pack(padx=20, pady=(0, 20), fill="x")

        def create_account():
            username = user_entry.get().strip()
            email = email_entry.get().strip()
            password = pwd_entry.get()

            if not username or not email or not password:
                messagebox.showwarning("⚠️ تحذير", "جميع الحقول مطلوبة!")
                return
            if len(username) < 3:
                messagebox.showwarning("⚠️ تحذير", "اسم المستخدم يجب أن يكون 3 أحرف على الأقل!")
                return
            if not is_valid_email(email):
                messagebox.showerror("❌ خطأ", "البريد الإلكتروني غير صحيح!")
                return
            if username in self.users:
                messagebox.showerror("❌ خطأ", "اسم المستخدم موجود مسبقًا!")
                return

            hashed = hash_password(password)
            self.users[username] = {
                "email": email,
                "password": hashed
            }
            save_users(self.users)
            messagebox.showinfo("✅ نجاح", "تم إنشاء الحساب بنجاح!")
            win.destroy()

        tk.Button(
            win,
            text="إنشاء الحساب",
            command=create_account,
            bg="#2ecc71",
            fg="white",
            font=("Arial", 10, "bold"),
            width=20
        ).pack(pady=10)

    def forgot_password_window(self):
        win = tk.Toplevel(self.root)
        win.title("❓ نسيت كلمة المرور")
        win.geometry("350x180")
        win.resizable(False, False)

        tk.Label(win, text="أدخل البريد الإلكتروني الخاص بك:", anchor="w", font=("Arial", 10)).pack(fill="x", padx=20, pady=(10, 0))
        email_entry = ttk.Entry(win, font=("Arial", 10), width=30)
        email_entry.pack(padx=20, pady=(0, 20), fill="x")

        def reset_check():
            email = email_entry.get().strip()
            if not email:
                messagebox.showwarning("⚠️ تحذير", "الرجاء إدخال البريد الإلكتروني!")
                return

            # البحث عن المستخدم بالبريد
            found_user = None
            for username, data in self.users.items():
                if isinstance(data, dict) and data.get("email") == email:
                    found_user = username
                    break

            if found_user:
                messagebox.showinfo(
                    "✅ تم التحقق",
                    f"تم العثور على حساب باسم: {found_user}\n(في التطبيق الحقيقي: سيتم إرسال رابط إعادة تعيين)"
                )
                # هنا في تطبيق واقعي: نُرسل بريدًا إلكترونيًا لاستعادة كلمة المرور
                win.destroy()
            else:
                messagebox.showerror("❌ خطأ", "لم يتم العثور على حساب بهذا البريد!")

        tk.Button(
            win,
            text="التحقق من البريد",
            command=reset_check,
            bg="#e74c3c",
            fg="white",
            font=("Arial", 10, "bold"),
            width=20
        ).pack(pady=10)

if __name__ == "__main__":
    root = tk.Tk()
    app = LoginApp(root)
    root.mainloop()