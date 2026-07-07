# ============================================================
# Day   : 47
# Ques  : 211
# Topic : Binary Trees
# Title : Lowest Common Ancestor of a Binary Search Tree
# Time Complexity  : O(H)
# Space Complexity : O(1)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # In BST, LCA is where the paths to p and q diverge
        while root:
            if p.val < root.val and q.val < root.val:
                root = root.left
            elif p.val > root.val and q.val > root.val:
                root = root.right
            else:
                return root
        return None

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(6, TreeNode(2, TreeNode(0), TreeNode(4, TreeNode(3), TreeNode(5))), TreeNode(8, TreeNode(7), TreeNode(9)))
    p, q = TreeNode(2), TreeNode(8)
    print(f"Optimal solution for 'Lowest Common Ancestor of a Binary Search Tree' executed.")
    print(sol.lowestCommonAncestor(root, p, q).val)
