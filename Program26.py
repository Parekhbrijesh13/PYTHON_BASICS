# Global variable
x = 10

def my_function():
    # Local variable
    y = 5
    print("Inside function - Global x:", x)  # can access global
    print("Inside function - Local y:", y)

# Calling function
my_function()

# Accessing global variable outside function
print("\nOutside function - Global x:", x)

# Trying to access local variable outside function will cause an error
# print(y)  # ❌ This will cause: NameError: name 'y' is not defined
