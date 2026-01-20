# ======================================================
# ASSIGNMENT 2 : PYTHON STRINGS
# ======================================================

# -------------------------------
# SET A
# -------------------------------

# Q1. Count number of vowels in a string
string = input("Enter a string: ")
vowels = "aeiouAEIOU"
count = 0
for ch in string:
    if ch in vowels:
        count += 1
print("Number of vowels:", count)


# Q2. Check if string is palindrome
string = input("Enter a string: ")
rev = string[::-1]
if string == rev:
    print("Palindrome")
else:
    print("Not a palindrome")


# Q3. Reverse a string without using built-in reverse
string = input("Enter a string: ")
rev = ""
for ch in string:
    rev = ch + rev
print("Reversed string:", rev)


# Q4. Count frequency of each character
string = input("Enter a string: ")
freq = {}
for ch in string:
    freq[ch] = freq.get(ch, 0) + 1

print("Character frequency:")
for key, value in freq.items():
    print(key, ":", value)


# Q5. Remove all whitespace from a string
string = input("Enter a string: ")
result = ""
for ch in string:
    if ch != " ":
        result += ch
print("String without spaces:", result)

print("\n")


# -------------------------------
# SET B
# -------------------------------

# Q1. First non-repeating character
string = input("Enter a string: ")
for ch in string:
    if string.count(ch) == 1:
        print("First non-repeating character:", ch)
        break
else:
    print("No non-repeating character found")


# Q2. Check if two strings are anagrams
s1 = input("Enter first string: ")
s2 = input("Enter second string: ")

if sorted(s1) == sorted(s2):
    print("Anagrams")
else:
    print("Not anagrams")


# Q3. Convert string to title case (without title())
string = input("Enter a string: ")
words = string.split()
title_string = ""

for word in words:
    title_string += word[0].upper() + word[1:].lower() + " "

print("Title Case:", title_string.strip())


# Q4. Replace substring with another substring
string = input("Enter main string: ")
old = input("Enter substring to replace: ")
new = input("Enter new substring: ")
print("Updated string:", string.replace(old, new))

print("\n")


# -------------------------------
# SET C
# -------------------------------

# Q1. Find the longest word in a sentence
sentence = input("Enter a sentence: ")
words = sentence.split()
longest = words[0]

for word in words:
    if len(word) > len(longest):
        longest = word

print("Longest word:", longest)


# Q2. Check string contains only digits, alphabets or both
string = input("Enter a string: ")

if string.isdigit():
    print("String contains only digits")
elif string.isalpha():
    print("String contains only alphabets")
elif string.isalnum():
    print("String contains both digits and alphabets")
else:
    print("String contains special characters")
