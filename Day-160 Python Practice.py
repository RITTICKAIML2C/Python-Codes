# Python 1: Find the Top K Frequent Elements
from collections import Counter
import heapq
def top_k_frequent(nums, k):
    freq = Counter(nums)
    return [
        num for num, count in
        heapq.nlargest(k, freq.items(), key=lambda x: x[1])
    ]
print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))

# Python 2: Maximum Sum Subarray of Size K
def max_sum_subarray(nums, k):
    window_sum = sum(nums[:k])
    maximum = window_sum
    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        maximum = max(maximum, window_sum)
    return maximum
print(max_sum_subarray([2, 1, 5, 1, 3, 2], 3))
