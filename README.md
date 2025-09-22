📄 README (place in README.md or README.txt)
Discount Calculator

Overview
This script calculates the final price of an item after applying a discount only if the discount is 20% or higher.
If the discount is below 20%, the original price is returned.

How It Works

1. Function:

calculate_discount(price, discount_percent)


price – original price (float)

discount_percent – percentage discount (float)

Returns the discounted price if discount_percent >= 20, otherwise returns the original price.

2. User Input:
The script prompts for the original price and discount percentage, then prints the final price.

Usage

Run the script with Python 3:

python discount_calculator.py


Follow the prompts:

Enter the original price of the item: 100
Enter the discount percentage: 25
Final price: 75.00


If you enter a discount less than 20%:

Enter the original price of the item: 100
Enter the discount percentage: 10
Final price: 100.00