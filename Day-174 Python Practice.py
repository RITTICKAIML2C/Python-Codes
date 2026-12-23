# Exercise 1: Minimum Size Subarray Sum
def min_subarray_length(target, nums):
    left = 0
    current_sum = 0
    minimum = float("inf")
    for right in range(len(nums)):
        current_sum += nums[right]
        while current_sum >= target:
            minimum = min(minimum, right - left + 1)
            current_sum -= nums[left]
            left += 1
    return 0 if minimum == float("inf") else minimum
print(min_subarray_length(7, [2, 3, 1, 2, 4, 3]))

# Exercise 2: Merge K Sorted Lists
import heapq
def merge_k_sorted_lists(lists):
    heap = []
    for i, arr in enumerate(lists):
        if arr:
            heapq.heappush(heap, (arr[0], i, 0))
    result = []
    while heap:
        value, list_index, element_index = heapq.heappop(heap)
        result.append(value)
        next_index = element_index + 1
        if next_index < len(lists[list_index]):
            next_value = lists[list_index][next_index]
            heapq.heappush(
                heap,
                (next_value, list_index, next_index)
            )
    return result


print(merge_k_sorted_lists([[1, 4, 7], [2, 5, 8], [3, 6, 9]]))
