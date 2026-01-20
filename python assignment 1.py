
# ======================================================
# ASSIGNMENT 1 : BASIC PYTHON
# ======================================================

# -------------------------------
# SET A
# -------------------------------

# Q1. Calculate average of numbers in a list
numbers = [10, 20, 30, 40, 50]
average = sum(numbers) / len(numbers)
print("Average:", average)


# Q2. Check duplicate values among 6 integers
nums = [32, 10, 45, 90, 45, 6]
if len(nums) != len(set(nums)):
    print("DUPLICATES")
else:
    print("ALL UNIQUE")


# Q3. Check if number is between 1 and 50
n = int(input("Enter a number: "))
if 1 <= n <= 50:
    print("Ok")
else:
    print("Out of range")


# Q4. Find sum of digits of a number
num = int(input("Enter a number: "))
sum_digits = 0
temp = num
while temp > 0:
    sum_digits += temp % 10
    temp //= 10
print("Sum of digits:", sum_digits)


# Q5. Print Fibonacci series
n = int(input("Enter number of terms: "))
a, b = 0, 1
print("Fibonacci Series:")
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b

print("\n")


# -------------------------------
# SET B
# -------------------------------

# Q1. Display all prime numbers till n
n = int(input("Enter n: "))
print("Prime numbers are:")
for num in range(2, n + 1):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num, end=" ")

print("\n")


# Q2. Check identity of two numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
if a == b:
    print("SAME identity")
else:
    print("DIFFERENT identity")


# Q3. Display pattern
for i in range(4, 0, -1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# Q4. Reverse a given number
num = int(input("Enter a number: "))
rev = 0
while num > 0:
    rev = rev * 10 + num % 10
    num //= 10
print("Reversed number:", rev)

print("\n")


# -------------------------------
# SET C
# -------------------------------

# Q1. Sequential search in a sorted list
def sequential_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1

arr = [10, 20, 30, 40, 50]
key = int(input("Enter element to search: "))

result = sequential_search(arr, key)
if result != -1:
    print("Element found at index:", result)
else:
    print("Element not found")
