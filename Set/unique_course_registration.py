# unique course registration

courses = set()

print("====COURSE REGISTRATION====")

for i in range(4):
    course = input("Enter the course:").strip().title()
    courses.add(course)

print("\nREGISTERED COURSE")

for course in sorted(courses):
    print(course)

print("Total courses:",len(courses))
    
