# Sample dictionary
my_dict = {'apple': 3, 'banana': 1, 'cherry': 5, 'date': 2}

# Sort by value (ascending)
ascending = dict(sorted(my_dict.items(), key=lambda item: item[1]))

# Sort by value (descending)
descending = dict(sorted(my_dict.items(), key=lambda item: item[1], reverse=True))

print("Original Dictionary:", my_dict)
print("Ascending Order:", ascending)
print("Descending Order:", descending)
