#Unit 3 Challenge : Fuel Calculator

kilometers = float(input("Enter kilometers you will drive: "))
petrol_price = float(input("Enter petrol price per liter: "))
liters_needed = float(kilometers / 10)
total_cost = round(liters_needed * petrol_price, 2)

print(f"Total cost: ${total_cost}")