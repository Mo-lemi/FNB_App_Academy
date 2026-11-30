number_one = float(input("Enter the first number: "))
number_two = float(input("Enter the second number: "))
if number_two == 0:
    print("Error: Division by zero is not allowed.")
else:
    print(round(number_one + number_two, 2))
    print(round(number_one - number_two, 2))
    print(round(number_one * number_two, 2))
    print(round(number_one / number_two, 2))
    print(round(number_one // number_two, 2))
    print(round(number_one % number_two, 2))
