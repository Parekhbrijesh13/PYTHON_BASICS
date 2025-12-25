# i) dict() → Creating a dictionary using constructor
dict1 = dict(name="Alice", age=25, city="New York")
print("Initial dict1:", dict1)

# ii) len() → Number of key-value pairs
print("\nLength of dict1:", len(dict1))

# iii) clear() → Removes all items
dict2 = dict1.copy()
dict2.clear()
print("After clear(), dict2:", dict2)

# iv) get() → Get value for a key (returns None if not found)
print("\nValue of 'name':", dict1.get("name"))
print("Value of 'country' (not found):", dict1.get("country", "Not Available"))

# v) pop() → Removes item with given key
removed_age = dict1.pop("age")
print("\nRemoved 'age':", removed_age)
print("After pop('age'):", dict1)

# vi) popitem() → Removes and returns last inserted item
last_item = dict1.popitem()
print("\nLast item removed (popitem):", last_item)
print("After popitem():", dict1)

# vii) keys() → Returns all keys
dict3 = {"a": 1, "b": 2, "c": 3}
print("\nKeys in dict3:", dict3.keys())

# viii) values() → Returns all values
print("Values in dict3:", dict3.values())

# ix) items() → Returns all key-value pairs
print("Items in dict3:", dict3.items())

# x) copy() → Returns shallow copy
dict4 = dict3.copy()
print("\nCopy of dict3 (dict4):", dict4)

# xi) update() → Adds or updates key-value pairs
dict4.update({"d": 4, "b": 20})
print("After update({'d': 4, 'b': 20}):", dict4)
