x = range(1, 6)

for i in x:
    for j in range(1, i + 1):
        print(i, end=" ")
    print()

print()
print()

for i in range(ord('A'), ord('F')):
    for j in range(ord('A'), i + 1):
        print(chr(j), end=" ")
    print()

print()
print()

for i in range(6, 0, -1):   # From 6 down to 1
    for j in range(1, i + 1):
        print("*", end=" ")
    print()




