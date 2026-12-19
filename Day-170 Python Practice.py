# Python 1: Find the Kth Largest Element Without Sorting
import heapq
def kth_largest(nums, k):
    heap = []
    for num in nums:
        heapq.heappush(heap, num)
        if len(heap) > k:
            heapq.heappop(heap)
    return heap[0]
print(kth_largest([3, 2, 1, 5, 6, 4], 2))

# Python 2: Find the Maximum Product Subarray
def max_product(nums):
    max_product = nums[0]
    min_product = nums[0]
    result = nums[0]
    for num in nums[1:]:
        if num < 0:
            max_product, min_product = min_product, max_product
        max_product = max(num, max_product * num)
        min_product = min(num, min_product * num)
        result = max(result, max_product)
    return result
print(max_product([2, 3, -2, 4]))
