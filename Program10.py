# Sample string
text = "Python"

# i) Indexing (Positive and Negative)
print("Positive Indexing:")
print("text[0]:", text[0])    # First character
print("text[3]:", text[3])    # Fourth character

print("\nNegative Indexing:")
print("text[-1]:", text[-1])  # Last character
print("text[-4]:", text[-4])  # Third character from end

# ii) Slice Operator
print("\nUsing Slice Operator:")
print("text[1:4]:", text[1:4])      # Characters from index 1 to 3
print("text[:3]:", text[:3])        # From beginning to index 2
print("text[2:]:", text[2:])        # From index 2 to end
print("text[-4:-1]:", text[-4:-1])  # Using negative slicing
