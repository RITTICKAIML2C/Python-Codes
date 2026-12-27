# Exercise 1: Longest Repeating Character Replacement
from collections import Counter

def character_replacement(s, k):
    count = Counter()
    left = 0
    max_frequency = 0
    answer = 0

    for right in range(len(s)):
        count[s[right]] += 1
        max_frequency = max(max_frequency, count[s[right]])

        while (right - left + 1) - max_frequency > k:
            count[s[left]] -= 1
            left += 1

        answer = max(answer, right - left + 1)

    return answer


print(character_replacement("AABABBA", 1))


# Exercise 2: Topological Sorting Using Kahn's Algorithm
from collections import deque

def topological_sort(n, edges):
    graph = [[] for _ in range(n)]
    indegree = [0] * n

    for u, v in edges:
        graph[u].append(v)
        indegree[v] += 1

    queue = deque(
        i for i in range(n) if indegree[i] == 0
    )

    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        for neighbor in graph[node]:
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(order) != n:
        return []  # Cycle exists

    return order


print(topological_sort(
    4,
    [(0, 1), (0, 2), (1, 3), (2, 3)]
))
