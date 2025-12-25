# File name
filename = "sample.txt"

# Write sample content to file (for demo)
with open(filename, "w") as file:
    file.write("Python is easy to learn.\n")
    file.write("It is powerful and flexible.\n")
    file.write("File handling is important.\n")

# Initialize counters
char_count = 0
word_count = 0
line_count = 0

# Read file and count
with open(filename, "r") as file:
    for line in file:
        line_count += 1
        char_count += len(line)
        word_count += len(line.split())

# Print the results
print("Number of Lines     :", line_count)
print("Number of Words     :", word_count)
print("Number of Characters:", char_count)
