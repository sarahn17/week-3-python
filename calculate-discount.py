# Week 1 Assignment - calculate_discount function

def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    If discount_percent is 20% or higher, apply the discount.
    Otherwise, return the original price.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price


# --- Main program ---
# Prompt user for original price and discount percentage
try:
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Call the function to calculate final price
    final_price = calculate_discount(price, discount_percent)

    # Output the result
    if discount_percent >= 20:
        print(f"Final price after {discount_percent}% discount: {final_price:.2f}")
    else:
        print(f"No discount applied. Original price: {final_price:.2f}")

except ValueError:
    print("Please enter valid numeric values for price and discount.")