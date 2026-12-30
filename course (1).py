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


# دریافت عدد صحیح و غیرمنفی از کاربر
def get_number(message):
    while True:
        try:
            number = int(input(message))
            if number <= 0:
                return number
            print("عدد نباید منفی باشد.")
        except ValueError:
            print("لطفاً یک عدد صحیح وارد کنید.")


# دریافت اطلاعات یک دوره و دانشجویان آن
def create_course():
    title = input("عنوان دوره: ")
    instructor = input("نام مدرس: ")
    capacity = get_number("ظرفیت دوره: ")
    course = Course(title, instructor, capacity)

    count = get_number("چند دانشجو می‌خواهید ثبت‌نام کنید؟ ")
    for i in range(count):
        name = input(f"نام دانشجوی {i + 1}: ")
        course.enroll(name)

    return course


# و) برنامه اصلی
print("--- دوره اول ---")
course1 = create_course()

print("\n--- دوره دوم ---")
course2 = create_course()

print("\n--- اطلاعات دوره‌ها ---")
print(course1)
print(course1.get_status())
print(course2)
print(course2.get_status())

if course1 > course2:
    print(f"دوره {course1.title} دانشجوی بیشتری دارد.")
elif course2 > course1:
    print(f"دوره {course2.title} دانشجوی بیشتری دارد.")
else:
    print("تعداد دانشجویان دو دوره برابر است.")
