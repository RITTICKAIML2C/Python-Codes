1. Find the Most Frequent Element
Difficulty: Easy
Given a list of integers, return the element that appears most frequently. If multiple elements have the same frequency, return the smallest one.
Example:
nums = [4, 2, 4, 3, 2, 4, 2]

Output: 2
Both 2 and 4 appear 3 times, so return the smaller element.
Solution:
from collections import Counter

def most_frequent(nums):
    freq = Counter(nums)
    max_count = max(freq.values())

    candidates = [
        num for num, count in freq.items()
        if count == max_count
    ]

    return min(candidates)
2. Search in a Rotated Sorted Array
Difficulty: Medium
Given a rotated sorted array with distinct elements and a target, return its index. If the target doesn't exist, return -1.
Example:
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

Output: 4
Solution:
def search(nums, target):
    left = 0
    right = len(nums) - 1

    while left <= right:
        mid = (left + right) // 2

        if nums[mid] == target:
            return mid

        # Left half is sorted
        if nums[left] <= nums[mid]:
            if nums[left] <= target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1

        # Right half is sorted
        else:
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1
