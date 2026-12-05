#student profile generator



print("====STUDENT PROFILE====")

name = input("Enter your name:").strip()
college = input("Enter your college name:").strip()
course = input("Enter your course name:").strip()

print("\n====STUDENT PROFILE DETAILS====")

print("Student Name:",name.upper())
print("College Name:",college.upper())
print("Course:",course.title())
print("Name Length:",len(name))
