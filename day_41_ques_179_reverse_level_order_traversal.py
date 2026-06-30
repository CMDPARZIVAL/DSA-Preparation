# ============================================================
# Day   : 41
# Ques  : 179
# Topic : Binary Trees
# Title : Reverse Level Order Traversal
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def reverseLevelOrder(self, root: TreeNode) -> list[list[int]]:
        if not root: return []
        result = []
        q = deque([root])
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left: q.append(node.left)
                if node.right: q.append(node.right)
            result.append(level)
        return result[::-1]

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(f"Optimal solution for 'Reverse Level Order Traversal' executed.")
    print(sol.reverseLevelOrder(root))
