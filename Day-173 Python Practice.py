# Exercise 1: Find All Elements Appearing More Than ⌊n/3⌋ Times
def majority_elements(nums):
    candidate1 = candidate2 = None
    count1 = count2 = 0

    for num in nums:
        if num == candidate1:
            count1 += 1
        elif num == candidate2:
            count2 += 1
        elif count1 == 0:
            candidate1 = num
            count1 = 1
        elif count2 == 0:
            candidate2 = num
            count2 = 1
        else:
            count1 -= 1
            count2 -= 1

    result = []

    for candidate in (candidate1, candidate2):
        if candidate is not None and nums.count(candidate) > len(nums) // 3:
            if candidate not in result:
                result.append(candidate)

    return result

# Exercise 2: Search in a Nearly Sorted Array
def search_nearly_sorted(nums, target):
    left, right = 0, len(nums) - 1

    while left <= right:
        mid = left + (right - left) // 2

        if nums[mid] == target:
            return mid

        if mid - 1 >= left and nums[mid - 1] == target:
            return mid - 1

        if mid + 1 <= right and nums[mid + 1] == target:
            return mid + 1

        if target < nums[mid]:
            right = mid - 2
        else:
            left = mid + 2

    return -1


print(search_nearly_sorted([10, 3, 40, 20, 50, 80, 70], 40))
print(majority_elements([1, 2, 3, 1, 1, 2, 2]))
