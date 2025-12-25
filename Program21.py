# 1️⃣ Creating a set using curly braces { }
set1 = {1, 2, 3, 4}
print("Set1 (using {}):", set1)

# 2️⃣ Creating a set using the set() constructor from a list
set2 = set([10, 20, 30, 40])
print("Set2 (from list):", set2)

# 3️⃣ Creating a set from a tuple
set3 = set((100, 200, 300))
print("Set3 (from tuple):", set3)

# 4️⃣ Creating a set from a string
set4 = set("hello")
print("Set4 (from string):", set4)

# 5️⃣ Creating an empty set
set5 = set()  # Note: {} creates an empty dictionary, not a set
print("Set5 (empty set):", set5)

# 6️⃣ Creating a set from another set (copy)
set6 = set(set1)
print("Set6 (copy of set1):", set6)

# 7️⃣ Creating a set from a range
set7 = set(range(1, 6))
print("Set7 (from range):", set7)
