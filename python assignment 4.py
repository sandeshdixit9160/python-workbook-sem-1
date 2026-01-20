# ======================================================
# ASSIGNMENT 4 : PYTHON SET
# ======================================================

# -------------------------------
# SET A
# -------------------------------

# Q1. Union, Intersection and Difference of two sets
set1 = set(input("Enter elements of first set separated by space: ").split())
set2 = set(input("Enter elements of second set separated by space: ").split())

print("Union:", set1 | set2)
print("Intersection:", set1 & set2)
print("Difference (Set1 - Set2):", set1 - set2)


# Q2. Check if a set is subset of another
if set1.issubset(set2):
    print("Set1 is a subset of Set2")
else:
    print("Set1 is not a subset of Set2")


# Q3. Remove duplicates from list using set
lst = [1, 2, 2, 3, 4, 4, 5]
unique_list = list(set(lst))
print("List without duplicates:", unique_list)


# Q4. Elements present in first set but not in second
print("Elements only in first set:", set1 - set2)


# Q5. Check if two sets are disjoint
if set1.isdisjoint(set2):
    print("Sets are disjoint")
else:
    print("Sets are not disjoint")

print("\n")


# -------------------------------
# SET B
# -------------------------------

# Q1. Symmetric difference of two sets
print("Symmetric Difference:", set1 ^ set2)


# Q2. Add multiple elements to a set
s = set()
elements = input("Enter elements to add separated by space: ").split()
s.update(elements)
print("Updated set:", s)


# Q3. Length of set and check element existence
print("Length of set:", len(s))
element = input("Enter element to check: ")

if element in s:
    print("Element exists in set")
else:
    print("Element does not exist")

print("\n")


# -------------------------------
# SET C
# -------------------------------

# Q1. Common and unique words from two sentences
sentence1 = input("Enter first sentence: ").split()
sentence2 = input("Enter second sentence: ").split()

set1 = set(sentence1)
set2 = set(sentence2)

print("Common words:", set1 & set2)
print("Unique to first sentence:", set1 - set2)
print("Unique to second sentence:", set2 - set1)


# Q2. Perform all set operations on three sets
a = set(input("Enter elements of set A: ").split())
b = set(input("Enter elements of set B: ").split())
c = set(input("Enter elements of set C: ").split())

print("Union:", a | b | c)
print("Intersection:", a & b & c)
print("Difference (A - B - C):", a - b - c)
print("Symmetric Difference:", a ^ b ^ c)
