# Create an empty list
"""empty_list =[]
print()

# A list of numbers
numbers = [1, 2, 3, 4, 5]
print(numbers)

# Use * Operator
triples = [1, 2, 3] * 3
print(triples)

# Reverse the given list
alist = [100, 200, 300, 400, 500]
alist = alist[::-1]
print(alist, "\n")"""

# function to check whether
# First and last letter match
"""def match_words(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
            lst.append(words)

    print("List of words with first and last character same\n", lst)
    return ctr

count = match_words(["abc", "cfc", "xyz", "aba", "1221"])
print("Nummber of words having first and last character same:", count)"""

L = [4, 5, 1, 2, 9, 7, 10, 8]
print("Original list:", L)

# Variable to store the sum of
# The list
count = 0

# Finding the sum
for i in L:
    count += i

# Divide the total elements by
# number of elements
avg = count/len(L)

print("sum = ", count)
print("Average = ", avg)

# Sorting the elements of the list
L.sort()

# printing the first element
print("Smallest element is:", L[0])

# printing the last element
print("Largest element is:", L[-1])