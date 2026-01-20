# ======================================================
# ASSIGNMENT 6 : FUNCTIONS IN PYTHON
# ======================================================

# -------------------------------
# SET A
# -------------------------------

# Q1. Function to find maximum of three numbers
def max_of_three(a, b, c):
    return max(a, b, c)

print("Maximum:", max_of_three(10, 25, 15))


# Q2. Function to check if number is prime
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

num = int(input("Enter a number: "))
if is_prime(num):
    print("Prime number")
else:
    print("Not a prime number")


# Q3. Factorial (Iterative)
def factorial_iterative(n):
    fact = 1
    for i in range(1, n + 1):
        fact *= i
    return fact

# Factorial (Recursive)
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)

n = int(input("Enter number: "))
print("Factorial (Iterative):", factorial_iterative(n))
print("Factorial (Recursive):", factorial_recursive(n))


# Q4. Function to return unique elements from list
def unique_list(lst):
    return list(set(lst))

print("Unique elements:", unique_list([1, 2, 2, 3, 4, 4, 5]))


# Q5. Function to calculate sum of even numbers
def sum_even(lst):
    total = 0
    for num in lst:
        if num % 2 == 0:
            total += num
    return total

print("Sum of even numbers:", sum_even([1, 2, 3, 4, 5, 6]))

print("\n")


# -------------------------------
# SET B
# -------------------------------

# Q1. Temperature conversion
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

def fahrenheit_to_celsius(f):
    return (f - 32) * 5/9

c = float(input("Enter temperature in Celsius: "))
print("In Fahrenheit:", celsius_to_fahrenheit(c))

f = float(input("Enter temperature in Fahrenheit: "))
print("In Celsius:", fahrenheit_to_celsius(f))


# Q2. Count vowels and consonants
def count_vowels_consonants(s):
    vowels = "aeiouAEIOU"
    v = c = 0
    for ch in s:
        if ch.isalpha():
            if ch in vowels:
                v += 1
            else:
                c += 1
    return v, c

string = input("Enter string: ")
vowels, consonants = count_vowels_consonants(string)
print("Vowels:", vowels)
print("Consonants:", consonants)


# Q3. Average of variable number of arguments
def average(*args):
    return sum(args) / len(args)

print("Average:", average(10, 20, 30, 40))


# Q4. Lambda function to find maximum of three numbers
maximum = lambda a, b, c: max(a, b, c)
print("Maximum using lambda:", maximum(5, 15, 10))

print("\n")


# -------------------------------
# SET C
# -------------------------------

# Q1. Recursive function to find sum of digits
def sum_of_digits(n):
    if n == 0:
        return 0
    return n % 10 + sum_of_digits(n // 10)

num = int(input("Enter number: "))
print("Sum of digits:", sum_of_digits(num))


# Q2. Count even and odd numbers in a list
def count_even_odd(lst):
    result = {"even": 0, "odd": 0}
    for num in lst:
        if num % 2 == 0:
            result["even"] += 1
        else:
            result["odd"] += 1
    return result

print("Even & Odd count:", count_even_odd([1, 2, 3, 4, 5]))
