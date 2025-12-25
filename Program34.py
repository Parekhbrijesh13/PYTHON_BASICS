
def is_vowel(char):
    # Ensure input is a single character
    if len(char) != 1:
        raise ValueError("Input must be a single character.")

    # Check if the character is a vowel (case-insensitive)
    return char.lower() in 'aeiou'


# Example usage:
print(is_vowel('a'))  # True
print(is_vowel('E'))  # True
print(is_vowel('z'))  # False
