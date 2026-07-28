def get_tip_percentage():
    """asks user for a % to tip"""
    return float(input("what percent tip-number only: "))

def calculate_tip(bill,tip_percent):
    """takes in bill and tip percentage to find tip amount"""
    return bill*(tip_percent/100)

def print_summary(bill,tip_amount,tax,total):
    """print the bill summary"""
    print("\nSummary:")
    print(f"Bill: {(bill):.2f}")
    print(f"Tax: {tax:.2f}")
    print(f"tip amount: {(tip_amount):.2f}")
    print(f"Total: {(total):.2f}")

def get_tax(bill):
    return bill*.0825


def customer_pay(bill_amount):
    tip = get_tip_percentage()
    tax_amount = get_tax(bill_amount)
    tip_amount = calculate_tip(bill_amount,tip)
    total = bill_amount+tip_amount+tax_amount
    print_summary(bill_amount,tip_amount,tax_amount,total)
    return tip_amount


evenly_divided = "y"
amount_to_pay = 0
total_tip = 0


bill_amount = float(input("enter bill amount: "))
split_amount = int(input("how many ways to split? "))


if split_amount > 1:
    evenly_divided = input("divided evenly? (y/n): ")


if evenly_divided == "y":
    amount_to_pay = bill_amount/split_amount


for i in range(split_amount):
    print(f"\nRemaining amount: {bill_amount:.2f}")

    if evenly_divided == "y":
        print(f"\nBill amount = {amount_to_pay}")
    elif i == split_amount-1:
        amount_to_pay = bill_amount  
    else:
        amount_to_pay = float(input(f"How much does person {i+1} want to pay? "))

    total_tip += customer_pay(amount_to_pay)
    bill_amount -= amount_to_pay


print(f"\nThank you for the {total_tip:.2f} tip!")