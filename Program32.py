def armstrong(value):
    digits = str(value)  # convert number to string for iteration
    power = len(digits)  # power depends on number of digits
    total = sum(int(digit) ** power for digit in digits)
    return total == value

num = int(input("Enter the number: "))

if armstrong(num):
    print("The number is an Armstrong number")
else:
    print("The number is not an Armstrong number")

