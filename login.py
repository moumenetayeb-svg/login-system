# login.py

import json
import os

# مسار ملف الحسابات
USERS_FILE = "users.json"

def load_users():
    """تحميل الحسابات من ملف JSON"""
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        # إنشاء حساب افتراضي أول مرة
        return {"admin": "123456"}

def save_users(users):
    """حفظ الحسابات إلى ملف JSON"""
    with open(USERS_FILE, "w", encoding="utf-8") as f:
        json.dump(users, f, ensure_ascii=False, indent=4)

def signup(users):
    print("=== إنشاء حساب جديد ===")
    new_user = input("اسم المستخدم الجديد: ").strip()
    if not new_user:
        print("❌ اسم المستخدم لا يمكن أن يكون فارغًا.")
        return
    if new_user in users:
        print("❌ اسم المستخدم موجود مسبقًا!")
        return
    new_pwd = input("كلمة المرور الجديدة: ").strip()
    if not new_pwd:
        print("❌ كلمة المرور لا يمكن أن تكون فارغة.")
        return
    users[new_user] = new_pwd
    save_users(users)
    print("✅ تم إنشاء الحساب بنجاح!")

def login(users):
    user = input("اسم المستخدم: ").strip()
    pwd = input("كلمة المرور: ").strip()
    if user in users and users[user] == pwd:
        print("✅ مرحبًا بك! تم تسجيل الدخول بنجاح.")
        return True
    else:
        print("❌ خطأ: اسم المستخدم أو كلمة المرور غير صحيحة.")
        return False

def main():
    users = load_users()
    while True:
        print("\n=== نظام تسجيل الدخول ===")
        print("(1) تسجيل دخول")
        print("(2) إنشاء حساب")
        print("(3) خروج")
        choice = input("اختر رقم الخيار: ").strip()

        if choice == "1":
            login(users)
        elif choice == "2":
            signup(users)
        elif choice == "3":
            print("وداعًا!")
            break
        else:
            print("❌ اختيار غير صالح.")

if __name__ == "__main__":
    main()