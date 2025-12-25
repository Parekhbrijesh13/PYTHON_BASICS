# File name
filename = "sample.txt"

# Create and write sample content to the file (for demo)
with open(filename, "w") as file:
    file.write("Hello World! Welcome to Python programming.")

# Dictionary to store character frequencies
char_freq = {}

# Reading the file and counting characters
with open(filename, "r") as file:
    content = file.read()
    for char in content:
        if char != " ":  # ignoring spaces (optional)
            char_freq[char] = char_freq.get(char, 0) + 1

# Displaying character frequencies
print("Character Frequency in file:")
for char, freq in char_freq.items():
    print(f"'{char}': {freq}")
