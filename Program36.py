# Original list
items = ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']

# Indices to remove
remove_indices = [0, 2, 3, 5]

# Create a new list excluding elements at those indices
result = [item for idx, item in enumerate(items) if idx not in remove_indices]

print(result)
