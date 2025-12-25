# Function to reverse a user-defined value
def reverse_value(value):
    return value[::-1]  # slicing to reverse

# Taking input from user
user_value = input("Enter a value: ")
reversed_value = reverse_value(user_value)

# Displaying output
print("Reversed value:", reversed_value)