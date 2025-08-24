def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

def user_prompt():
    try:
        original_price = float(input("Enter the original price of the item: "))
        
        discount_percentage = float(input("Enter the discount percentage: "))

        final_price = calculate_discount(original_price, discount_percentage)
        
        print("\n--- Result ---")
        
        if final_price != original_price:
            print(f"A discount of {discount_percentage}% was applied.")
            print(f"The final price is: ${final_price:.2f}")
        else:
            print(f"The discount of {discount_percentage}% was too low. No discount was applied.")
            print(f"The original price remains: ${original_price:.2f}")

    except ValueError:
        print("Invalid input. Please enter a valid number for both price and discount percentage.")

user_prompt()