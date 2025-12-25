def get_values():
    return 10, 20, 30  # returning multiple values

# store result
result = get_values()
print("Returned as tuple:", result)

# unpack result
a, b, c = get_values()
print("a:", a)
print("b:", b)
print("c:", c)
