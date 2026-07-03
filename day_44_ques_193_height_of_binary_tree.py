# ============================================================
# Day   : 44
# Ques  : 193
# Topic : Binary Trees
# Title : Height of Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def height(self, root: TreeNode) -> int:
        if not root: return 0
        return 1 + max(self.height(root.left), self.height(root.right))

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    print(f"Optimal solution for 'Height of Binary Tree' executed.")
    print(sol.height(root))
