# Exercise 1: Daily Temperatures
def daily_temperatures(temperatures):
    result = [0] * len(temperatures)
    stack = []
    for i, temp in enumerate(temperatures):
        while stack and temperatures[stack[-1]] < temp:
            previous = stack.pop()
            result[previous] = i - previous
        stack.append(i)
    return result
print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))

# Exercise 2: Generate All Valid Parentheses
def generate_parentheses(n):
    result = []
    def backtrack(current, opened, closed):
        if len(current) == 2 * n:
            result.append(current)
            return
        if opened < n:
            backtrack(current + "(", opened + 1, closed)
        if closed < opened:
            backtrack(current + ")", opened, closed + 1)
    backtrack("", 0, 0)
    return result
print(generate_parentheses(3))
