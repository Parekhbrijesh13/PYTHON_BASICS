# i) Arithmetic Operators
print("=== Arithmetic Operators ===")
a = 10
b = 3
print("a + b =", a + b)   # Addition
print("a - b =", a - b)   # Subtraction
print("a * b =", a * b)   # Multiplication
print("a / b =", a / b)   # Division (float)
print("a // b =", a // b) # Floor Division
print("a % b =", a % b)   # Modulus
print("a ** b =", a ** b) # Exponentiation

# ii) Relational Operators
print("\n=== Relational Operators ===")
print("a > b :", a > b)
print("a < b :", a < b)
print("a == b:", a == b)
print("a != b:", a != b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)

# iii) Assignment Operators
print("\n=== Assignment Operators ===")
x = 5
print("Initial x:", x)
x += 3
print("x += 3 ->", x)
x -= 2
print("x -= 2 ->", x)
x *= 4
print("x *= 4 ->", x)
x /= 3
print("x /= 3 ->", x)
x %= 5
print("x %= 5 ->", x)
x **= 2
print("x **= 2 ->", x)

# iv) Logical Operators
print("\n=== Logical Operators ===")
p = True
q = False
print("p and q:", p and q)
print("p or q :", p or q)
print("not p  :", not p)

# v) Bitwise Operators
print("\n=== Bitwise Operators ===")
m = 5   # Binary: 0101
n = 3   # Binary: 0011
print("m & n =", m & n)  # AND
print("m | n =", m | n)  # OR
print("m ^ n =", m ^ n)  # XOR
print("~m =", ~m)        # NOT
print("m << 1 =", m << 1) # Left shift
print("m >> 1 =", m >> 1) # Right shift

# vi) Ternary Operator
print("\n=== Ternary Operator ===")
num = 7
result = "Even" if num % 2 == 0 else "Odd"
print(f"{num} is {result}")
