# Conversion rates from: September 16, 2025 at 1:54 PM UTC 
# USD → INR = 88.03
# USD → GBP = 0.73
# USD → CNY = 7.12

def convertCurrency(dollar):
    """Convert USD to INR, GBP, and CNY"""
    inr = dollar * 88.03   # Indian Rupee
    gbp = dollar * 0.73    # British Pound
    cny = dollar * 7.12    # Chinese Yuan
    return inr, gbp, cny   # return tuple

def display():
    while True:
        userIn = input("Enter dollar ($) (* to exit): ").strip()

        if userIn == "*":
            print("Bye")
            break

        dollar_values = userIn.split("@")

        #header
        print(f"{'Dollar ($)':<15}{'Indian Ruppe (R)':<20}{'British (Pound)':<20}{'China (Y)':<20}")

        for val in dollar_values:
            dollar = float(val.strip())
            inr, gbp, cny = convertCurrency(dollar)
            print(f"{dollar:<15}{inr:<20.2f}{gbp:<20.2f}{cny:<20.2f}")

display()
