# 1️⃣ Creating a dictionary using curly braces { }
dict1 = {"name": "Alice", "age": 25, "city": "New York"}
print("Dict1 (using {}):", dict1)

# 2️⃣ Creating an empty dictionary
dict2 = {}
print("Dict2 (empty):", dict2)

# 3️⃣ Using dict() constructor with keyword arguments
dict3 = dict(name="Bob", age=30, city="London")
print("Dict3 (using dict() with keywords):", dict3)

# 4️⃣ Using dict() constructor with list of tuples
dict4 = dict([("name", "Charlie"), ("age", 35), ("city", "Paris")])
print("Dict4 (using list of tuples):", dict4)

# 5️⃣ Creating dictionary from two lists using zip()
keys = ["name", "age", "city"]
values = ["David", 40, "Berlin"]
dict5 = dict(zip(keys, values))
print("Dict5 (from two lists using zip):", dict5)

# 6️⃣ Creating dictionary with default values using fromkeys()
dict6 = dict.fromkeys(["id", "status"], "Not Assigned")
print("Dict6 (using fromkeys()):", dict6)

# 7️⃣ Copying a dictionary
dict7 = dict1.copy()
print("Dict7 (copy of dict1):", dict7)

# 8️⃣ Nested dictionary
dict8 = {
    "emp1": {"name": "Eve", "age": 28},
    "emp2": {"name": "Frank", "age": 33}
}
print("Dict8 (nested dictionary):", dict8)
