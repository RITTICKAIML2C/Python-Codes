# Python 1: Find the Longest Subarray With Equal 0s and 1s
def find_max_length(nums):
    first_seen = {0: -1}
    balance = 0
    longest = 0
    for i, num in enumerate(nums):
        balance += 1 if num == 1 else -1
        if balance in first_seen:
            longest = max(longest, i - first_seen[balance])
        else:
            first_seen[balance] = i
    return longest
print(find_max_length([0, 1, 0, 1, 1, 1, 0]))
