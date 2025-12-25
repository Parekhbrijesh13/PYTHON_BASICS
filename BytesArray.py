element = [1,2,3,4,5]
b = bytearray (element)
print(b)
print(b[0])

for i in b:
    print(i,end = " ")

b[0] = 100
print(" ")

for i in b:
    print(i,end = " ")
