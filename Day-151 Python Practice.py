# Python 1 — Find the Missing Number in a Sequence
def find_missing(nums):
    n = len(nums) + 1
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(nums)
    return expected_sum - actual_sum
print(find_missing([1, 2, 4, 5, 6]))

# Python 2 — Find the Longest Substring Without Repeating Characters
def longest_unique_substring(s):
    seen = {}
    left = 0
    maximum = 0
    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        maximum = max(maximum, right - left + 1)
    return maximum
print(longest_unique_substring("abcabcbb"))
