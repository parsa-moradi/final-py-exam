class Course:
    # الف) سازنده
    def __init__(self, title, instructor, capacity):
        self.title = title
        self.instructor = instructor
        self.capacity = capacity
        self.students = []

    # ب) ثبت‌نام دانشجو
    def enroll(self, name):
        if name in self.students:
            print(f"{name} قبلاً در دوره {self.title} ثبت‌نام کرده است.")
        elif len(self.students) >= self.capacity:
            print(f"ظرفیت دوره {self.title} تکمیل است؛ {name} ثبت‌نام نشد.")
        else:
            self.students.append(name)
            print(f"{name} در دوره {self.title} ثبت‌نام شد.")

    # ج) وضعیت دوره
    def get_status(self):
        count = len(self.students)
        if self.capacity > 0:
            percent = count / self.capacity * 100
        else:
            percent = 0
        return {
            "enrolled": count,
            "remaining": self.capacity - count,
            "percent": round(percent, 2),
        }

    # د) نمایش خوانا
    def __str__(self):
        return (f"عنوان دوره: {self.title} | مدرس: {self.instructor} | "
                f"تعداد ثبت‌نام‌شده: {len(self.students)}")

    # هـ) مقایسه بر اساس تعداد دانشجو
    def __gt__(self, other):
        return len(self.students) > len(other.students)


# و) آزمایش برنامه
python_course = Course("برنامه‌نویسی پایتون", "دکتر احمدی", 3)
java_course = Course("برنامه‌نویسی جاوا", "دکتر رضایی", 5)

python_course.enroll("علی")
python_course.enroll("سارا")
python_course.enroll("رضا")
python_course.enroll("مریم")  # ظرفیت تکمیل است

java_course.enroll("نگار")
java_course.enroll("حسین")
java_course.enroll("نگار")  # تکراری

print(python_course)
print(python_course.get_status())
print(java_course)
print(java_course.get_status())

if python_course > java_course:
    print(f"دوره {python_course.title} دانشجوی بیشتری دارد.")
elif java_course > python_course:
    print(f"دوره {java_course.title} دانشجوی بیشتری دارد.")
else:
    print("تعداد دانشجویان دو دوره برابر است.")
