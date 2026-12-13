# Python 1: Find the First Duplicate Element
def first_duplicate(nums):
    seen = set()
    for num in nums:
        if num in seen:
            return num
        seen.add(num)
    return -1
print(first_duplicate([5, 3, 4, 3, 5, 6]))

# Python 2: Implement Binary Search Recursively
def binary_search(nums, target):
    def search(left, right):
        if left > right:
            return -1
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] > target:
            return search(left, mid - 1)
        return search(mid + 1, right)
    return search(0, len(nums) - 1)


print(binary_search([2, 5, 8, 12, 16, 23, 38], 16))
