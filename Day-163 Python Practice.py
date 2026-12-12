# Python 1: Find the Longest Consecutive Sequence
def longest_consecutive(nums):
    num_set = set(nums)
    longest = 0
    for num in num_set:
        if num - 1 not in num_set:
            current = num
            length = 1
            while current + 1 in num_set:
                current += 1
                length += 1
            longest = max(longest, length)
    return longest
print(longest_consecutive([100, 4, 200, 1, 3, 2]))

# Python 2: Implement a Min Stack
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []
    def push(self, x):
        self.stack.append(x)
        if not self.min_stack or x <= self.min_stack[-1]:
            self.min_stack.append(x)
    def pop(self):
        if not self.stack:
            return None
        x = self.stack.pop()
        if x == self.min_stack[-1]:
            self.min_stack.pop()
        return x
    def top(self):
        return self.stack[-1] if self.stack else None
    def get_min(self):
        return self.min_stack[-1] if self.min_stack else None
s = MinStack()
s.push(5)
s.push(2)
s.push(8)
print(s.get_min())  # 2
s.pop()
print(s.top())      # 2
