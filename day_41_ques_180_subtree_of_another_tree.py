# ============================================================
# Day   : 41
# Ques  : 180
# Topic : Binary Trees
# Title : Subtree of Another Tree
# Time Complexity  : O(M * N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def isSubtree(self, root: TreeNode, subRoot: TreeNode) -> bool:
        def isSame(s, t):
            if not s and not t: return True
            if not s or not t: return False
            return s.val == t.val and isSame(s.left, t.left) and isSame(s.right, t.right)

        if not root: return False
        if isSame(root, subRoot): return True
        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
    sub = TreeNode(4, TreeNode(1), TreeNode(2))
    print(f"Optimal solution for 'Subtree of Another Tree' executed.")
    print(sol.isSubtree(root, sub))
