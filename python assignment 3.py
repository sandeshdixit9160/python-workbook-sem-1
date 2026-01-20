# ======================================================
# ASSIGNMENT 3 : PYTHON TUPLE
# ======================================================

# -------------------------------
# SET A
# -------------------------------

# Q1. Find maximum and minimum without using max() and min()
t = (10, 5, 20, 8, 15)
maximum = t[0]
minimum = t[0]

for num in t:
    if num > maximum:
        maximum = num
    if num < minimum:
        minimum = num

print("Maximum:", maximum)
print("Minimum:", minimum)


# Q2. Count occurrence of each element
t = (1, 2, 3, 2, 1, 3, 2)
freq = {}

for item in t:
    freq[item] = freq.get(item, 0) + 1

print("Element frequency:")
for k, v in freq.items():
    print(k, ":", v)


# Q3. Convert tuple of strings into a single string
t = ("Hello", "World", "Python")
result = ""

for word in t:
    result += word

print("Combined string:", result)


# Q4. Sum of all even numbers in a tuple
t = (1, 2, 3, 4, 5, 6)
sum_even = 0

for num in t:
    if num % 2 == 0:
        sum_even += num

print("Sum of even numbers:", sum_even)


# Q5. Remove duplicates from a tuple
t = (1, 2, 3, 2, 4, 1, 5)
unique_tuple = tuple(set(t))
print("Tuple after removing duplicates:", unique_tuple)

print("\n")


# -------------------------------
# SET B
# -------------------------------

# Q1. Find second largest element in a tuple
t = (10, 20, 5, 40, 30)
unique = list(set(t))
unique.sort(reverse=True)
print("Second largest element:", unique[1])


# Q2. Sort tuple of tuples by second element
t = ((1, 5), (3, 2), (2, 8))
sorted_tuple = tuple(sorted(t, key=lambda x: x[1]))
print("Sorted tuple:", sorted_tuple)


# Q3. Check if all elements are unique
t = (1, 2, 3, 4, 5)
if len(t) == len(set(t)):
    print("All elements are unique")
else:
    print("Duplicate elements found")


# Q4. Swap first and last elements
t = (10, 20, 30, 40)
t = (t[-1],) + t[1:-1] + (t[0],)
print("Tuple after swapping:", t)

print("\n")


# -------------------------------
# SET C
# -------------------------------

# Q1. Find common elements between two tuples
t1 = (1, 2, 3, 4)
t2 = (3, 4, 5, 6)
common = tuple(set(t1) & set(t2))
print("Common elements:", common)


# Q2. Create tuple of squares from 1 to n
n = int(input("Enter n: "))
squares = ()

for i in range(1, n + 1):
    squares += (i * i,)

print("Tuple of squares:", squares)
