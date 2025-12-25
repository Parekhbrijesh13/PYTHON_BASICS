# Tuple creation
t = (10, 20, 30, 40)
print("Tuple:", t)

# Length of tuple
print("\nLength of Tuple:")
print(len(t))

# Count of a specific value
print("\nCount of 10 in Tuple:")
print(t.count(10))

# Index of a value
print("\nIndex of 30 in Tuple:")
print(t.index(30))  # returns first occurrence

# Sorted tuple (returns a list)
print("\nSorted Tuple:")
print(sorted(t))  # returns a new sorted list

# Minimum value in tuple
print("\nMinimum value in Tuple:")
print(min(t))

# Maximum value in tuple
print("\nMaximum value in Tuple:")
print(max(t))

# Comparing tuples (Python 3 way)
t2 = (10, 20, 30)
print("\nComparing Tuples (t vs t2):")
print("t > t2:", t > t2)
print("t < t2:", t < t2)
print("t == t2:", t == t2)

# Reversing tuple
print("\nReversed Tuple:")
print(tuple(reversed(t)))  # returns a reversed tuple


