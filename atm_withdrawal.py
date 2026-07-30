#Unit 4 Challenge Task: ATM Withdrawal

balance = 500
withdrawal_amount = float(input("Enter the amount you want to withdraw: "))

if withdrawal_amount <= 0:
    print("Invalid amount. You must withdraw more than R0.")
elif withdrawal_amount > balance:
    print("Declined. Insufficient funds.")
else:
    balance -= withdrawal_amount
    print(f"Withdrawal successful. New Balance: {balance}")