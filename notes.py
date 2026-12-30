try:
    # الف) ایجاد فایل و نوشتن سه یادداشت
    with open("notes.txt", "w", encoding="utf-8") as file:
        file.write("مطالعه درس پایتون\n")
        file.write("انجام تمرین برنامه‌نویسی\n")
        file.write("ورزش روزانه\n")

    # ب) خواندن خط‌به‌خط با readline
    with open("notes.txt", "r", encoding="utf-8") as file:
        number = 1
        line = file.readline()
        while line != "":
            print(f"{number}. {line.strip()}")
            number += 1
            line = file.readline()

# ج) مدیریت خطاها
except FileNotFoundError:
    print("خطا: فایل یا مسیر آن پیدا نشد.")
except PermissionError:
    print("خطا: اجازه دسترسی به فایل را ندارید.")
except OSError as error:
    print(f"خطا در کار با فایل: {error}")
