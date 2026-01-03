def print_fibonacci(n):
    """Print the first n Fibonacci numbers"""
    a, b = 0, 1
    print(f"First {n} Fibonacci numbers:")
    for i in range(n):
        print(a, end=' ')
        a, b = b, a + b
    print()  # New line at the end

if __name__ == "__main__":
    # Print first 10 Fibonacci numbers
    print_fibonacci(10)
