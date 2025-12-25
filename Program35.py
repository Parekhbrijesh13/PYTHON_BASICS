def compute_length(data):
    count = 0
    for _ in data:
        count += 1
    return count

# Example usage:
print(compute_length([1, 2, 3, 4]))   # 4
print(compute_length("Hello"))        # 5
