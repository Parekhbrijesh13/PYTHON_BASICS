# Source and destination file names
source_file = "source.txt"
destination_file = "destination.txt"

# Write some data to source file (for demonstration)
with open(source_file, "w") as src:
    src.write("This is the content of the source file.\n")
    src.write("It will be copied to the destination file.")

# Copying content from source to destination
with open(source_file, "r") as src, open(destination_file, "w") as dest:
    for line in src:
        dest.write(line)

print("File copied successfully.")
