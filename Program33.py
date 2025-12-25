def palindome(value):
    return value[::-1]

num = input("Enter a value: ")
reversenum = palindome(num)

if reversenum == num:
    print("The number is an Palindrome number")
else:
    print("The number is not an Palindrome number")