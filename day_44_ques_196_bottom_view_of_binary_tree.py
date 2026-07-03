# ============================================================
# Day   : 44
# Ques  : 196
# Topic : Binary Trees
# Title : Bottom View of Binary Tree
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def bottomView(self, root: TreeNode) -> list[int]:
        if not root: return []
        col_map = {}
        q = deque([(root, 0)])
        while q:
            node, col = q.popleft()
            col_map[col] = node.val  # overwrite: last BFS node at col is bottom
            if node.left: q.append((node.left, col - 1))
            if node.right: q.append((node.right, col + 1))
        return [col_map[k] for k in sorted(col_map)]

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(20, TreeNode(8, TreeNode(5), TreeNode(3, TreeNode(10), TreeNode(14))), TreeNode(22))
    print(f"Optimal solution for 'Bottom View of Binary Tree' executed.")
    print(sol.bottomView(root))
