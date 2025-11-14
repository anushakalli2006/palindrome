word = input("Enter a word: ")

# Convert to lowercase so it works for any case
word_lower = word.lower()

# Check palindrome
if word_lower == word_lower[::-1]:
    print(word, "is a palindrome")
else:
    print(word, "is not a palindrome")
