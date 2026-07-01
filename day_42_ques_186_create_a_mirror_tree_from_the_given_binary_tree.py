# ============================================================
# Day   : 42
# Ques  : 186
# Topic : Binary Trees
# Title : Create a mirror tree from the given binary tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def mirror(self, root: TreeNode) -> TreeNode:
        if not root: return None
        root.left, root.right = self.mirror(root.right), self.mirror(root.left)
        return root

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2), TreeNode(3))
    sol.mirror(root)
    print(f"Optimal solution for 'Create a mirror tree from the given binary tree' executed.")
    print("Mirror tree created successfully.")
