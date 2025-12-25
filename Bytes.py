element = [1,2,3,4,5]
element[0] = 100
b = bytes(element)
print(b)
print(b[0])

for i in b:
    print(i,end = " ")
