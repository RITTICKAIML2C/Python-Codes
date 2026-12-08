# Python 1: Find All Pairs with a Given Sum
def find_pairs(nums, target):
    seen = set()
    pairs = set()
    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)
    return sorted(pairs)
print(find_pairs([1, 5, 7, -1, 5], 6))

# Python 2: Longest Subarray with Sum K
def longest_subarray(nums, k):
    prefix_sum = 0
    first_seen = {0: -1}
    longest = 0
    for i, num in enumerate(nums):
        prefix_sum += num
        if prefix_sum - k in first_seen:
            longest = max(
                longest,
                i - first_seen[prefix_sum - k]
            )
        if prefix_sum not in first_seen:
            first_seen[prefix_sum] = i
    return longest


print(longest_subarray([10, 5, 2, 7, 1, 9], 15))
