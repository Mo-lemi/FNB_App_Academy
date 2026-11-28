#Unit 1 Practical Task: Student Information

first_name = str(input("Enter your first name: ")).upper().title()
surname = str(input("Enter your surname: ")).upper().title()
age = int(input("Enter your age: "))
favorite_number = round(float(input("Enter your favorite number: ")), 2)

print(f"Welcome {first_name} {surname}")
print(age * 12)
print(type(first_name))
print(type(surname))
print(type(age))
print(type(favorite_number))