# Python 1: Find the Most Frequent Element
from collections import Counter
def most_frequent(nums):
    freq = Counter(nums)
    highest = max(freq.values())
    return min(num for num, count in freq.items()
               if count == highest)
print(most_frequent([4, 2, 4, 3, 2, 4, 2]))

# Python 2: Rotate a Matrix 90 Degrees Clockwise
def rotate_matrix(matrix):
    return [list(row) for row in zip(*matrix[::-1])]
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
print(rotate_matrix(matrix))
