# Python 1: Find the Intersection of Two Lists
def intersection(a, b):
    return list(set(a) & set(b))
print(intersection([1, 2, 2, 3, 4], [2, 3, 5, 6]))

# Python 2: Check Whether Two Strings Are Rotations
def are_rotations(s1, s2):
    return len(s1) == len(s2) and s2 in (s1 + s1)

print(are_rotations("ABCD", "CDAB"))
