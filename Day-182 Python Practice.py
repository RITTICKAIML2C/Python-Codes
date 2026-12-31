1. Find the Longest Subarray With Equal 0s and 1s
Difficulty: Medium
Given a binary array, find the maximum length of a contiguous subarray containing an equal number of 0s and 1s.
Example:
nums = [0, 1, 0, 1, 1, 0]

Output: 6
Solution:
def find_max_length(nums):
    first_seen = {0: -1}
    balance = 0
    max_length = 0

    for i, num in enumerate(nums):
        if num == 1:
            balance += 1
        else:
            balance -= 1

        if balance in first_seen:
            max_length = max(max_length, i - first_seen[balance])
        else:
            first_seen[balance] = i

    return max_length
2. Implement a Min Stack
Difficulty: Medium
Design a stack supporting:
push(val)
pop()
top()
getMin() — returns the minimum element in O(1).
Solution:
class MinStack:

    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)

        if not self.min_stack:
            self.min_stack.append(val)
        else:
            self.min_stack.append(
                min(val, self.min_stack[-1])
            )

    def pop(self):
        if self.stack:
            self.stack.pop()
            self.min_stack.pop()

    def top(self):
        return self.stack[-1]

    def getMin(self):
        return self.min_stack[-1]
