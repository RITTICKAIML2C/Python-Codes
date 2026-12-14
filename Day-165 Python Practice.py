# Python 1: Find the Longest Substring Without Repeating Characters
def longest_unique_substring(s):
    seen = {}
    left = 0
    longest = 0
    for right, char in enumerate(s):
        if char in seen and seen[char] >= left:
            left = seen[char] + 1
        seen[char] = right
        longest = max(longest, right - left + 1)
    return longest
print(longest_unique_substring("abcabcbb"))

# Python 2: Merge Two Dictionaries by Adding Values
def merge_dicts(a, b):
    result = a.copy()
    for key, value in b.items():
        result[key] = result.get(key, 0) + value
    return result
print(merge_dicts(
    {"apple": 10, "banana": 20},
    {"banana": 30, "orange": 40}
))
