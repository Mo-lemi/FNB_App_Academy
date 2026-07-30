# Unit 3 Practical task: Calculator
number_one = float(input("Enter the first number: "))
number_two = float(input("Enter the second number: "))

if number_two == 0:
    print("Error: Division by zero is not allowed.")
else:
    addition = round(number_one + number_two, 2)
    subtraction = round(number_one - number_two, 2)
    multiplication = round(number_one * number_two, 2)
    division = round(number_one / number_two, 2)
    floor_division = round(number_one // number_two, 2)
    modulus = round(number_one % number_two, 2)
    
    print(f"{'Operation':<15} {'Result':>10}")
    print(f"{'-' * 15:<15} {'-' * 10:>10}")
    print(f"{'Addition':<15} {addition:>10}")
    print(f"{'Subtraction':<15} {subtraction:>10}")
    print(f"{'Multiplication':<15} {multiplication:>10}")
    print(f"{'Division':<15} {division:>10}")
    print(f"{'Floor Division':<15} {floor_division:>10}")
    print(f"{'Modulus':<15} {modulus:>10}")
