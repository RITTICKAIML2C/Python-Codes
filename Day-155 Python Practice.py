# Python 1: Move All Zeros to the End
def move_zeros(nums):
    result = [x for x in nums if x != 0]
    result.extend([0] * (len(nums) - len(result)))
    return result
print(move_zeros([0, 1, 0, 3, 12]))

# Python 2: Find the Longest Consecutive Sequence
def longest_consecutive(nums):
    values = set(nums)
    longest = 0
    for num in values:
        if num - 1 not in values:
            current = num
            length = 1
            while current + 1 in values:
                current += 1
                length += 1
            longest = max(longest, length)
    return longest


print(longest_consecutive([100, 4, 200, 1, 3, 2]))
