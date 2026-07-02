# ============================================================
# Day   : 43
# Ques  : 189
# Topic : Binary Trees
# Title : Transform to Sum Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def toSumTree(self, root: TreeNode) -> int:
        if not root: return 0
        old_val = root.val
        root.val = self.toSumTree(root.left) + self.toSumTree(root.right)
        return root.val + old_val

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(10, TreeNode(1, TreeNode(2), TreeNode(3)), TreeNode(4, TreeNode(5), TreeNode(6)))
    sol.toSumTree(root)
    print(f"Optimal solution for 'Transform to Sum Tree' executed.")
    print("Sum tree transformation complete.")
