# i) input() - Taking user input
name = input("Enter your name: ")
age = input("Enter your age: ")

# ii) print() - Display output
print("Welcome", name)

# iii) sep - Change separator between printed values
print("Python", "is", "fun", sep=" - ")

# iv) end - Change what comes at the end of the print statement
print("This is line 1", end=" | ")
print("This is line 2")

# v) Replacement Operator {} - Using str.format()
print("Hello, {}! You are {} years old.".format(name, age))
