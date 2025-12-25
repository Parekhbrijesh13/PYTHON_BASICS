# File name
filename = "sample.txt"

# Write some content to file (for demo purposes)
with open(filename, "w") as file:
    file.write("Python is fun.\n")
    file.write("Files are useful.\n")
    file.write("Let's reverse each line.\n")

# Read and print each line in reverse
print("Reversed lines from file:")
with open(filename, "r") as file:
    for line in file:
        print(line[::-1])
