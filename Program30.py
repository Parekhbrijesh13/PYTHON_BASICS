a = 0
b = 1

n = int(input("Enter value: "))

print("Fibonacci series:")

for i in range(n):
    c = a + b
    print(c, end=" ")
    a = b
    b = c