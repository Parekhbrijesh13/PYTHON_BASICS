# Initial set
set1 = {1, 2, 3}
print("Initial set1:", set1)

# i) add()
set1.add(4)
print("\nAfter add(4):", set1)

# ii) update() → Add multiple elements (list, tuple, set)
set1.update([5, 6], {7, 8})
print("After update([5, 6], {7, 8}):", set1)

# iii) copy() → Creates a shallow copy
set2 = set1.copy()
print("Copy of set1 (set2):", set2)

# iv) pop() → Removes and returns a random element
popped = set1.pop()
print(f"Element popped: {popped}")
print("After pop():", set1)

# v) remove() → Removes element (error if not found)
set1.remove(4)
print("After remove(4):", set1)

# vi) discard() → Removes element (no error if not found)
set1.discard(100)  # 100 not in set, no error
print("After discard(100):", set1)

# vii) clear() → Removes all elements
set3 = {10, 20, 30}
set3.clear()
print("After clear():", set3)

# viii) union() → Returns a new set with all elements
a = {1, 2, 3}
b = {3, 4, 5}
print("\nUnion of a & b:", a.union(b))

# ix) intersection() → Returns common elements
print("Intersection of a & b:", a.intersection(b))

# x) difference() → Elements in a but not in b
print("Difference of a - b:", a.difference(b))
