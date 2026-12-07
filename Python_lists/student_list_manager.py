# Student List Manager

students = []

print("===== STUDENT LIST MANAGER =====")

for i in range(3):
    name = input("Enter student name: ")
    students.append(name)

print("\n===== STUDENT DETAILS =====")

for student in students:
    print(student)

print("\nTotal Students:", len(students))
