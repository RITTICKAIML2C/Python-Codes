# Python 1: Find the Majority Element
def majority_element(nums):
    candidate = None
    count = 0
    for num in nums:
        if count == 0:
            candidate = num
        if num == candidate:
            count += 1
        else:
            count -= 1
    return candidate
print(majority_element([2, 2, 1, 1, 1, 2, 2]))

# Python 2: Generate All Subsets of a List
def subsets(nums):
    result = []
    def backtrack(index, current):
        if index == len(nums):
            result.append(current[:])
            return
        # Exclude current element
        backtrack(index + 1, current)
        # Include current element
        current.append(nums[index])
        backtrack(index + 1, current)
        current.pop()
    backtrack(0, [])
    return result


print(subsets([1, 2]))
