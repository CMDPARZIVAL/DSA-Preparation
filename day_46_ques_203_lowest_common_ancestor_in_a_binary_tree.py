# ============================================================
# Day   : 46
# Ques  : 203
# Topic : Binary Trees
# Title : Lowest Common Ancestor in a Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # If root is p or q, it's the LCA; otherwise check both subtrees
        if not root or root is p or root is q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        return root if left and right else left or right

if __name__ == "__main__":
    sol = Solution()
    n3 = TreeNode(3); n5 = TreeNode(5); n1 = TreeNode(1)
    n6 = TreeNode(6); n2 = TreeNode(2); n0 = TreeNode(0); n8 = TreeNode(8)
    n7 = TreeNode(7); n4 = TreeNode(4)
    n3.left = n5; n3.right = n1; n5.left = n6; n5.right = n2
    n1.left = n0; n1.right = n8; n2.left = n7; n2.right = n4
    print(f"Optimal solution for 'Lowest Common Ancestor in a Binary Tree' executed.")
    print(sol.lowestCommonAncestor(n3, n5, n1).val)
