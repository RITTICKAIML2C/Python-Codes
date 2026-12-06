# Python 1: Find the First Non-Repeating Character
from collections import Counter
def first_unique(s):
    freq = Counter(s)
    for char in s:
        if freq[char] == 1:
            return char
    return None
print(first_unique("aabbcde"))

# Python 2: Merge Overlapping Intervals
def merge_intervals(intervals):
    intervals.sort(key=lambda x: x[0])
    merged = []
    for start, end in intervals:
        if not merged or start > merged[-1][1]:
            merged.append([start, end])
        else:
            merged[-1][1] = max(merged[-1][1], end)
    return merged
print(merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]))
