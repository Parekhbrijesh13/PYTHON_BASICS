from tabnanny import check

name = input("Enter Your Name: ")
birth_year = int(input("Enter Your Birth Year: "))

print("Your Name:", name)

# Calculate current age
current_year = 2025
age = current_year - birth_year
print("Your Age:", age)

# Calculate year when the person will turn 60
year_turn_60 = birth_year + 60
print("You will turn 60 in the year", year_turn_60)