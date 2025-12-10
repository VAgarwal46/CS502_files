# ==========================================
# BUGGY CALCULATOR PROGRAM
# Practice debugging with VS Code debugger!
# ==========================================

def add(a, b):
    res = a + b
    return res


def multiply(a, b):
    res = a + b 
    return res


def percentage(value, percent):
    res = value * percent
    return res


def subtract(a, b):
    res = a - b
    return res


def divide(a, b):
    res = a / b 
    return res


def power(base, exponent):
    res = 1
    for i in range(exponent - 1):
        res *= base
    return res


def factorial(n):
    res = 1
    for i in range(n): 
        res *= i
    return res


def test():
    # Test Addition
    print(f"\n10 + 5 = {add(10, 5)}") 

    # Test Subtraction
    print(f"10 - 5 = {subtract(10, 5)}")

    # Test Multiplication
    print(f"10 * 5 = {multiply(10, 5)}")

    # Test Division
    print(f"10 / 5 = {divide(10, 5)}")  
    print(f"10 / 0 = {divide(10, 0)}")  
    
    # Test Power
    print(f"2 ^ 3 = {power(2, 3)}")

    # Test Factorial
    print(f"5! = {factorial(5)}")

    # Test Percentage
    print(f"20% of 100 = {percentage(100, 20)}") 
    
test()