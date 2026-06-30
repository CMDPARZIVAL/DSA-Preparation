# ============================================================
# Day   : 41
# Ques  : 178
# Topic : Binary Trees
# Title : Maximum Depth of Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxDepth(self, root: TreeNode) -> int:
        # DFS: max depth is 1 + max of left and right subtree depths
        if not root:
            return 0
        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(f"Optimal solution for 'Maximum Depth of Binary Tree' executed.")
    print(sol.maxDepth(root))
