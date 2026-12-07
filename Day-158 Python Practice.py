# Python 1: Find Common Elements in Three Sorted Lists
def common_elements(a, b, c):
    i = j = k = 0
    result = []
    while i < len(a) and j < len(b) and k < len(c):
        if a[i] == b[j] == c[k]:
            result.append(a[i])
            i += 1
            j += 1
            k += 1
        elif a[i] <= b[j] and a[i] <= c[k]:
            i += 1
        elif b[j] <= a[i] and b[j] <= c[k]:
            j += 1
        else:
            k += 1
    return result
print(common_elements(a, b, c))

# Python 2: Balanced Parentheses Checker
def is_balanced(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in "({[":
            stack.append(char)
        elif char in pairs:
            if not stack or stack.pop() != pairs[char]:
                return False
    return len(stack) == 0
print(is_balanced("{[()]}"))
