
#Factorial calculation using a loop
def factorial_by_loop(n):
    # Negative input check (stack)
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    result = 1  # Local variable (stack)
    for i in range(2, n + 1):
        result *= i  # Update local variable (stack)
    return result  # Return value (stack)

factorial_of_5 = factorial_by_loop(5)
print(factorial_of_5)  # Output: 120

# Memory Flow:
# - 'n', 'result', and 'i' are stored in the stack frame of the function.
# - Only one stack frame exists during iteration.
# - 'factorial_of_5' is saved in the stack after return.
# - Heap memory is not used in this code.


#Factorial calculation using recursion
def factorial_by_recursion(n):
    # Negative input check (stack)
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    # Base case (stack)
    if n == 0 or n == 1:
        return 1  # Return value (stack)
    # Recursive case (stack)
    return n * factorial_by_recursion(n - 1)  # Each call creates a new stack frame

factorial_of_5_rec = factorial_by_recursion(5)
print(factorial_of_5_rec)  # Output: 120

# Memory Flow:
# - Each call to 'factorial_by_recursion' creates a new stack frame.
# - For n=5, there are 6 stack frames (for n=5, 4, 3, 2, 1, 0).
# - 'n' is stored in each stack frame.
# - 'factorial_of_5_rec' is saved in the stack after return.
# - Heap memory is not used in this code.
# Note: Deep recursion can lead to stack overflow if the recursion depth exceeds the maximum stack size.