# ============================================================
# Day   : 43
# Ques  : 188
# Topic : Binary Trees
# Title : Check for Balanced Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def isBalanced(self, root: TreeNode) -> bool:
        # Return height or -1 if unbalanced
        def height(node):
            if not node: return 0
            lh = height(node.left)
            if lh == -1: return -1
            rh = height(node.right)
            if rh == -1: return -1
            if abs(lh - rh) > 1: return -1
            return 1 + max(lh, rh)
        return height(root) != -1

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(3), TreeNode(4)), TreeNode(2))
    print(f"Optimal solution for 'Check for Balanced Tree' executed.")
    print(sol.isBalanced(root))
