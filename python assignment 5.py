# ======================================================
# ASSIGNMENT 5 : PYTHON DICTIONARY
# ======================================================

# -------------------------------
# SET A
# -------------------------------

# Q1. Dictionary with roll number as key and name as value
students = {}
for i in range(5):
    roll = int(input("Enter roll number: "))
    name = input("Enter name: ")
    students[roll] = name

print("Student Dictionary:")
for k, v in students.items():
    print(k, ":", v)


# Q2. Count frequency of each word in a sentence
sentence = input("Enter a sentence: ")
words = sentence.split()
freq = {}

for word in words:
    freq[word] = freq.get(word, 0) + 1

print("Word frequency:", freq)


# Q3. Merge two dictionaries
dict1 = {1: "A", 2: "B"}
dict2 = {3: "C", 4: "D"}
merged = dict1.copy()
merged.update(dict2)

print("Merged Dictionary:", merged)


# Q4. Find key with maximum value
marks = {"Math": 85, "Science": 92, "English": 78}
max_key = max(marks, key=marks.get)
print("Key with maximum value:", max_key)


# Q5. Check if key exists in dictionary
key = input("Enter key to check: ")
if key in marks:
    print("Key exists")
else:
    print("Key does not exist")

print("\n")


# -------------------------------
# SET B
# -------------------------------

# Q1. Remove a key and handle error
d = {"a": 1, "b": 2, "c": 3}
key = input("Enter key to remove: ")

if key in d:
    d.pop(key)
    print("Updated dictionary:", d)
else:
    print("Key not found")


# Q2. Sort dictionary by values (descending)
sorted_dict = dict(sorted(marks.items(), key=lambda x: x[1], reverse=True))
print("Sorted dictionary:", sorted_dict)


# Q3. Create dictionary from two lists
keys = ["a", "b", "c"]
values = [10, 20, 30]
new_dict = dict(zip(keys, values))
print("Dictionary from lists:", new_dict)

print("\n")


# -------------------------------
# SET C
# -------------------------------

# Q1. Find all keys with same value
d = {"a": 1, "b": 2, "c": 1, "d": 2}
value = int(input("Enter value to search: "))
keys_list = []

for k, v in d.items():
    if v == value:
        keys_list.append(k)

print("Keys with value", value, ":", keys_list)


# Q2. Dictionary with numbers from 1 to n and their cubes
n = int(input("Enter n: "))
cube_dict = {}

for i in range(1, n + 1):
    cube_dict[i] = i ** 3

print("Cubes dictionary:", cube_dict)
