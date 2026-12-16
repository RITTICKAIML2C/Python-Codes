# Python 1: Find the Maximum Sum of a Circular Subarray
def max_circular_sum(nums):
    total = sum(nums)
    max_sum = min_sum = 0
    current_max = current_min = 0
    for num in nums:
        current_max = max(num, current_max + num)
        max_sum = max(max_sum, current_max)
        current_min = min(num, current_min + num)
        min_sum = min(min_sum, current_min)
    if max_sum < 0:
        return max_sum
    return max(max_sum, total - min_sum)
print(max_circular_sum([5, -3, 5]))

# Python 2: Evaluate a Mathematical Expression
def calculate(s):
    stack = []
    result = 0
    number = 0
    sign = 1
    for char in s:
        if char.isdigit():
            number = number * 10 + int(char)
        elif char == '+':
            result += sign * number
            number = 0
            sign = 1
        elif char == '-':
            result += sign * number
            number = 0
            sign = -1
        elif char == '(':
            stack.append(result)
            stack.append(sign)
            result = 0
            sign = 1
        elif char == ')':
            result += sign * number
            number = 0
            result *= stack.pop()
            result += stack.pop()
    return result + sign * number


print(calculate("(1+(4+5+2)-3)+(6+8)"))
