def power(base, exponent):
    """
    Calculate the power of a number using recursion.
    Args:
        base (float): The base number.
        exponent (int): The exponent.
    Returns:
        float: Result of base raised to the power of exponent.
    """
    if exponent == 0:
        return 1  # Base case
    elif exponent < 0:
        return 1 / power(base, -exponent)  # Handle negative exponents
    return base * power(base, exponent - 1)  # Recursive case

def main():
    try:
        base = float(input("Enter the base: "))
        exponent = int(input("Enter the exponent: "))
        result = power(base, exponent)
        print(f"{base} raised to the power of {exponent} is {result}")
    except ValueError:
        print("Invalid input! Please enter a number for the base and an integer for the exponent.")

if __name__ == "__main__":
    main()
