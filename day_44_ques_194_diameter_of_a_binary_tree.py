# ============================================================
# Day   : 44
# Ques  : 194
# Topic : Binary Trees
# Title : Diameter of a Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: TreeNode) -> int:
        self.diameter = 0
        def depth(node):
            if not node: return 0
            l = depth(node.left)
            r = depth(node.right)
            self.diameter = max(self.diameter, l + r)
            return 1 + max(l, r)
        depth(root)
        return self.diameter

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    print(f"Optimal solution for 'Diameter of a Binary Tree' executed.")
    print(sol.diameterOfBinaryTree(root))
