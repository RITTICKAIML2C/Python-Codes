Exercise 1: Find the First Non-Repeating Word
Task: Given a list of words, find the first word that appears exactly once. Return None if no such word exists.
Example:
words = ["apple", "banana", "apple", "orange", "banana", "grape"]

# Output: "orange"
Solution:
from collections import Counter

def first_unique_word(words):
    frequency = Counter(words)

    for word in words:
        if frequency[word] == 1:
            return word

    return None


print(first_unique_word([
    "apple", "banana", "apple",
    "orange", "banana", "grape"
]))
Time: O(n)
Space: O(n)
Exercise 2: Find the Kth Smallest Element Using Binary Search
Task: Given a sorted matrix where every row and column is sorted in ascending order, find the kth smallest element.
Example:
matrix = [
    [1, 5, 9],
    [10, 11, 13],
    [12, 13, 15]
]

k = 8

# Output: 13
Solution:
def kth_smallest(matrix, k):
    n = len(matrix)

    left = matrix[0][0]
    right = matrix[-1][-1]

    def count_less_equal(target):
        row = n - 1
        col = 0
        count = 0

        while row >= 0 and col < n:
            if matrix[row][col] <= target:
                count += row + 1
                col += 1
            else:
                row -= 1

        return count

    while left < right:
        mid = (left + right) // 2

        if count_less_equal(mid) < k:
            left = mid + 1
        else:
            right = mid

    return left


print(kth_smallest(matrix, 8))
Time: O(n log(max_value - min_value))
Space: O(1)
