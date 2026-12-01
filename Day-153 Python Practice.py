# Exercise 1: Find the Second Largest Unique Number
def second_largest(nums):
    largest = float('-inf')
    second = float('-inf')
    for num in nums:
        if num > largest:
            second = largest
            largest = num
        elif largest > num > second:
            second = num
    return second if second != float('-inf') else None
print(second_largest([10, 5, 20, 20, 8]))

# Exercise 2: Count Subarrays With Sum K
def subarray_sum(nums, k):
    prefix_sum = 0
    count = 0
    freq = {0: 1}
    for num in nums:
        prefix_sum += num
        count += freq.get(prefix_sum - k, 0)
        freq[prefix_sum] = freq.get(prefix_sum, 0) + 1
    return count
print(subarray_sum([1, 1, 1], 2))
# Output: 2
