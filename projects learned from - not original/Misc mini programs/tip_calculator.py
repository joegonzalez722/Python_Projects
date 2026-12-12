def calculate_tip(bill, percent):
    return bill * percent / 100

while True:
    try:
        bill = float(input("Bill amount: $"))
        percent = float(input("Tip percent: "))
        break
    except ValueError:
        print("Please enter nubmers only.")
        
tip = calculate_tip(bill, percent)
print(f"Tip: ${tip:.2f}")
print(f"Total: ${bill + tip:.2f}")

