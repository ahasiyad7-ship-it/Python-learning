a=int(input("Enter the no of sides:"))
b=int(input("Enter the no of sides:"))
c=int(input("Enter the no of sides:"))
if a==b & b==c:
    print("Equilateral traiangle")
elif a==b | b==c | a==c:
    print("Isosceles traiangle")
else:
    print("Scalene traiangle")
