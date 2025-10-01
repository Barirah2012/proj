def myfunction(n):
    # First Loop: for i in range(0, n+1)
    for i in range(0, n + 1):
        print("First Loop")

# Printing the complexities as requested
print("\n--- Time Complexity Analysis ---")
print("Time complexity of the First Loop: O(n)")
print("Time complexity of the Second Loop: O(infinity) for n >= 0 (due to j=1 and j=j**2, creating an infinite loop)")
print("Time complexity of the Third Loop: O(1) (constant time)")
print("Total Time Complexity: O(infinity) for n >= 0 (dominated by the infinite second loop)")

# Example usage (for demonstration, note the infinite loop in second loop if n > 0)
# myfunction(5)