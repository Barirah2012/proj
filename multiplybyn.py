def multiply_one_iteration(a, b):
    """
    Multiplies two numbers using a single iteration (direct multiplication).
    """
    return a * b

def multiply_n_iterations(a, b):
    """
    Multiplies two numbers using N iterations (repeated addition).
    N is determined by the absolute value of b.
    """
    result = 0
    # Handle negative numbers for 'a'
    if a < 0:
        a = -a
        sign = -1
    else:
        sign = 1

    # Perform repeated addition
    for _ in range(abs(b)):
        result += a
    
    return result * sign

# Get input from the user
try:
    num1 = int(input("Enter 'a' for a*b: "))
    num2 = int(input("Enter 'b' for a*b: "))
except ValueError:
    print("Invalid input. Please enter integers only.")
else:
    # Call the functions and print the results
    result_one_iteration = multiply_one_iteration(num1, num2)
    result_n_iterations = multiply_n_iterations(num1, num2)

    print(f"1 iteration: {result_one_iteration}")
    print(f"N iteration: {result_n_iterations}")