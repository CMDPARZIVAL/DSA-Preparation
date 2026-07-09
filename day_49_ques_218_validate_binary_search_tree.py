# ============================================================
# Day   : 49
# Ques  : 218
# Topic : Binary Search Trees
# Title : Validate Binary Search Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def isValidBST(self, root: TreeNode) -> bool:
        def validate(node, lo, hi):
            if not node: return True
            if node.val <= lo or node.val >= hi: return False
            return validate(node.left, lo, node.val) and validate(node.right, node.val, hi)
        return validate(root, float("-inf"), float("inf"))

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(2, TreeNode(1), TreeNode(3))
    print(f"Optimal solution for 'Validate Binary Search Tree' executed.")
    print(sol.isValidBST(root))
