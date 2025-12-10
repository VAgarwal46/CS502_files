def calculate_total(prices):
    """Calculate the total of all prices in the list"""
    total = 0
    for price in prices:
        total += price
    return total


def apply_discount(price, discount_percent):
    """Apply a discount percentage to a price"""
    discount_amount = (price * discount_percent)/100 
    final_price = price - discount_amount
    return final_price


def test():
    # Test 1: Calculate total
    cart = [10.99, 25.50, 5.00, 15.25]
    print(f"Cart items: {cart}")
    print(f"Total: ${calculate_total(cart):.2f}")
    print(f"Expected: $56.74\n")
    
    # Test 2: Apply discount
    original_price = 100.00
    discount = 20  # 20% off
    print(f"Original price: ${original_price}")
    print(f"Discount: {discount}%")
    print(f"Final price: ${apply_discount(original_price, discount):.2f}")
    print(f"Expected: $80.00")

test()