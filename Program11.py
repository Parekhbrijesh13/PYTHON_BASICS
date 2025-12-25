# File name
filename = "example.txt"

# Writing to a file
with open(filename, "w") as file:
    file.write("Hello, this is a test file.\n")
    file.write("We are writing and reading files in Python.")

print("Data written to file successfully.")
 
# Reading from a file
with open(filename, "r") as file:
    content = file.read()

print("\nContent of the file:")
print(content)
