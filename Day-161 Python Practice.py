# Python 1: Find the First Missing Positive Integer
def first_missing_positive(nums):
    values = set(nums)
    candidate = 1
    while candidate in values:
        candidate += 1
    return candidate
print(first_missing_positive([3, 4, -1, 1]))

# Python 2: Evaluate a Postfix Expression
def evaluate_postfix(tokens):
    stack = []
    for token in tokens:
        if token in {"+", "-", "*", "/"}:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))
        else:
            stack.append(int(token))
    return stack[-1]
print(evaluate_postfix(["2", "1", "+", "3", "*"]))
