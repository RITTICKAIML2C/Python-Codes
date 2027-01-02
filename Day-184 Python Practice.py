1. Maximum Sum Subarray of Size K
Difficulty: Easy
Topic: Sliding Window

Given an integer array nums and an integer k, find the maximum sum of any contiguous subarray of size k.

Example:
nums = [2, 1, 5, 1, 3, 2]
k = 3

Output: 9


Solution:
def max_sum_subarray(nums, k):
    if k > len(nums) or k <= 0:
        return None

    window_sum = sum(nums[:k])
    maximum = window_sum

    for i in range(k, len(nums)):
        window_sum += nums[i] - nums[i - k]
        maximum = max(maximum, window_sum)

    return maximum


Complexity: O(n) time, O(1) space.
2. Lowest Common Ancestor in a Binary Tree
Difficulty: Medium
Topic: Binary Trees, Recursion

Given a binary tree and two nodes p and q, find their lowest common ancestor (LCA).

Solution:
class Solution:
    def lowestCommonAncestor(self, root, p, q):
        if not root:
            return None

        if root == p or root == q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left and right:
            return root

        return left if left else right


Complexity:
- Time: O(n)
- Space: O(h), where h is the tree height due to recursion
