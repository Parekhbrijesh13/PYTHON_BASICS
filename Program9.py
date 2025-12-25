# i) break - Stop the loop when value is 3
print("Using break:")
for i in range(1, 6):
    if i == 3:
        break
    print(i)

# ii) continue - Skip printing when value is 3
print("\nUsing continue:")
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

# iii) pass - Do nothing, placeholder inside a loop
print("\nUsing pass:")
for i in range(1, 4):
    if i == 2:
        pass  # Placeholder for future code
    print(i)
