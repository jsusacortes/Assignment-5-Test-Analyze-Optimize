# 🔍 Problem 1: Find Most Frequent Element
# Given a list of integers, return the value that appears most frequently.
# If there's a tie, return any of the most frequent.
#
# Example:
# Input: [1, 3, 2, 3, 4, 1, 3]
# Output: 3

def most_frequent(numbers):
    freq = {}  
    for num in numbers:
        freq[num] = freq.get(num, 0) + 1  

    
    most_common = max(freq, key=freq.get)
    return most_common

print(most_frequent([1, 3, 2, 3, 4, 1, 3])) 

"""
Time and Space Analysis for problem 1:
- Best-case:    O(n) 
- Worst-case:   O(n)
- Average-case: O(n)
- Space complexity: O(k) where k is the number of unique elements 
- Why this approach? It's, efficient, and uses a dictionary to count frequencies in one pass.
- Could it be optimized? Not significantly

"""


# 🔍 Problem 2: Remove Duplicates While Preserving Order
# Write a function that returns a list with duplicates removed but preserves order.
#
# Example:
# Input: [4, 5, 4, 6, 5, 7]
# Output: [4, 5, 6, 7]

def remove_duplicates(nums):
    seen = set()
    result = []
    for num in nums:
        if num not in seen:
            seen.add(num)
            result.append(num)
    return result
"""
Time and Space Analysis for problem 2:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? Efficient and simple — uses a set for O(1) lookups and a list to preserve order.
- Could it be optimized? Not significantly
"""


# 🔍 Problem 3: Return All Pairs That Sum to Target
# Write a function that returns all unique pairs of numbers in the list that sum to a target.
# Order of output does not matter. Assume input list has no duplicates.
#
# Example:
# Input: ([1, 2, 3, 4], target=5)
# Output: [(1, 4), (2, 3)]

def find_pairs(nums, target):
    seen = set()
    pairs = []
    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.append((complement, num))
        seen.add(num)
    return pairs
"""
Time and Space Analysis for problem 3:
- Best-case:    O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? Efficient single pass using a set for O(1) lookups.
- Could it be optimized? Not significantly
"""


# 🔍 Problem 4: Simulate List Resizing (Amortized Cost)
# Create a function that adds n elements to a list that has a fixed initial capacity.
# When the list reaches capacity, simulate doubling its size by creating a new list
# and copying all values over (simulate this with print statements).
#
# Example:
# add_n_items(6) → should print when resizing happens.

def add_n_items(n):
    capacity = 1
    size = 0
    arr = []
    for i in range(n):
        if size == capacity:
            capacity *= 2
            print(f"Resizing: new capacity = {capacity}")
        arr.append(i)
        size += 1
    return arr
"""
Time and Space Analysis for problem 4:
- When do resizes happen? Whenever the list is full 
- What is the worst-case for a single append? O(n)
- What is the amortized time per append overall? O(1)
- Space complexity: O(n)
- Why does doubling reduce the cost overall? Because total copies grow geometrically, spreading cost evenly.
"""


# 🔍 Problem 5: Compute Running Totals
# Write a function that takes a list of numbers and returns a new list
# where each element is the sum of all elements up to that index.
#
# Example:
# Input: [1, 2, 3, 4]
# Output: [1, 3, 6, 10]
# Because: [1, 1+2, 1+2+3, 1+2+3+4]

def running_total(nums):
    result = []
    total = 0
    for num in nums:
        total += num
        result.append(total)
    return result
"""
Time and Space Analysis for problem 5:
- Best-case: O(n)
- Worst-case: O(n)
- Average-case: O(n)
- Space complexity: O(n)
- Why this approach? Simple one-pass accumulation of sums.
- Could it be optimized? No — must visit each element at least once.
"""
