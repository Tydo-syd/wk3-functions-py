def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    The discount is applied only if it is 20% or higher.
    """
    if discount_percent >= 20:
        final_price = price - (price * discount_percent / 100)
        return final_price
    else:
        return price


# Prompt the user for input
try:
    original_price = float(input("Enter the original price of the item: "))
    discount = float(input("Enter the discount percentage: "))
    final_price = calculate_discount(original_price, discount)
    print(f"Final price: {final_price:.2f}")
except ValueError:
    print("Please enter valid numeric values for price and discount.")
