# 1. Creating a list using square brackets []
fruits = ["apple", "banana", "cherry"]
print("List using []:", fruits)

# 2. Creating a list using list() constructor
numbers = list((1, 2, 3, 4))
print("List using list():", numbers)

# 3. Creating a list from a string
chars = list("hello")
print("List from string:", chars)

# 4. Creating a list using range()
evens = list(range(0, 10, 2))
print("List using range():", evens)

# 5. Creating a list using list comprehension
squares = [x*x for x in range(1, 6)]
print("List using list comprehension (squares):", squares)

# 6. Creating an empty list
empty_list = []
print("Empty list:", empty_list)
