# ============================================================
# Day   : 42
# Ques  : 185
# Topic : Binary Trees
# Title : ZigZag Tree Traversal
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def zigzagLevelOrder(self, root: TreeNode) -> list[list[int]]:
        if not root: return []
        result, q, left_to_right = [], deque([root]), True
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            result.append(level if left_to_right else level[::-1])
            left_to_right = not left_to_right
        return result

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(f"Optimal solution for 'ZigZag Tree Traversal' executed.")
    print(sol.zigzagLevelOrder(root))
