# ============================================================
# Day   : 45
# Ques  : 197
# Topic : Binary Trees
# Title : Diagonal Traversal of Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

from collections import defaultdict, deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def diagonalTraversal(self, root: TreeNode) -> list[list[int]]:
        if not root: return []
        diag_map = defaultdict(list)
        q = deque([(root, 0)])
        while q:
            node, d = q.popleft()
            diag_map[d].append(node.val)
            if node.left: q.append((node.left, d + 1))
            if node.right: q.append((node.right, d))
        return [diag_map[k] for k in sorted(diag_map)]

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6, TreeNode(4), TreeNode(7))), TreeNode(10, None, TreeNode(14, TreeNode(13), None)))
    print(f"Optimal solution for 'Diagonal Traversal of Binary Tree' executed.")
    print(sol.diagonalTraversal(root))
