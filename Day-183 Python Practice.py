1. Subarray Sum Divisible by K
Difficulty: Medium
Topic: Prefix Sum + Hash Map
Given an integer array nums and an integer k, count the number of non-empty subarrays whose sum is divisible by k.
Example:
nums = [4, 5, 0, -2, -3, 1]
k = 5

Output: 7
Solution:
def subarrays_div_by_k(nums, k):
    remainder_count = {0: 1}
    prefix_sum = 0
    result = 0

    for num in nums:
        prefix_sum += num
        remainder = prefix_sum % k

        result += remainder_count.get(remainder, 0)

        remainder_count[remainder] = (
            remainder_count.get(remainder, 0) + 1
        )

    return result


print(subarrays_div_by_k([4, 5, 0, -2, -3, 1], 5))
Complexity:
Time: O(n)
Space: O(min(n, k))
2. Find the Next Greater Element
Difficulty: Medium
Topic: Monotonic Stack
Given an array, find the next greater element for every position.
If no greater element exists to the right, return -1.
Example:
nums = [4, 5, 2, 10, 8]

Output = [5, 10, 10, -1, -1]
Solution:
def next_greater_elements(nums):
    result = [-1] * len(nums)
    stack = []

    for i in range(len(nums)):
        while stack and nums[i] > nums[stack[-1]]:
            index = stack.pop()
            result[index] = nums[i]

        stack.append(i)

    return result


print(next_greater_elements([4, 5, 2, 10, 8]))
Complexity:
Time: O(n)
Space: O(n)
