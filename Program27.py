# Example 1: Lambda to add two numbers
add = lambda x, y: x + y
print("Addition:", add(5, 3))  # Output: 8

# Example 2: Lambda to square a number
square = lambda n: n * n
print("Square:", square(4))  # Output: 16

# Example 3: Lambda to find even or odd
is_even = lambda num: "Even" if num % 2 == 0 else "Odd"
print("Number 7 is:", is_even(7))  # Output: Odd

# Example 4: Lambda with map() to double each number in a list
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print("Doubled List:", doubled)  # Output: [2, 4, 6, 8, 10]

# Example 5: Lambda with filter() to get only even numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_numbers)  # Output: [2, 4]
