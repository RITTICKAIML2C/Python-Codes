# Exercise 1: Longest Consecutive Increasing Subarray
def longest_increasing_subarray(nums):
    if not nums:
        return 0
    best = current = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current += 1
        else:
            current = 1
        best = max(best, current)
    return best
print(longest_increasing_subarray([1, 2, 3, 2, 3, 4, 5, 1]))

# Exercise 2: Implement a Queue Using Two Stacks
class MyQueue:
    def __init__(self):
        self.in_stack = []
        self.out_stack = []
    def enqueue(self, x):
        self.in_stack.append(x)
    def transfer(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())
    def dequeue(self):
        self.transfer()
        if not self.out_stack:
            return None
        return self.out_stack.pop()
    def peek(self):
        self.transfer()
        if not self.out_stack:
            return None
        return self.out_stack[-1]
    def empty(self):
        return not self.in_stack and not self.out_stack
q = MyQueue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
print(q.dequeue())  # 10
print(q.peek())     # 20
print(q.empty())    # False
