# Exercise 1: Koko Eating Bananas
def min_eating_speed(piles, h):
    left = 1
    right = max(piles)

    while left < right:
        mid = (left + right) // 2

        hours = sum(
            (pile + mid - 1) // mid
            for pile in piles
        )

        if hours <= h:
            right = mid
        else:
            left = mid + 1

    return left


print(min_eating_speed([3, 6, 7, 11], 8))


# Exercise 2: Combination Sum
def combination_sum(candidates, target):
    candidates.sort()
    result = []

    def backtrack(start, remaining, path):
        if remaining == 0:
            result.append(path[:])
            return

        for i in range(start, len(candidates)):
            num = candidates[i]

            if num > remaining:
                break

            path.append(num)

            backtrack(
                i,
                remaining - num,
                path
            )

            path.pop()

    backtrack(0, target, [])
    return result


print(combination_sum([2, 3, 6, 7], 7))
