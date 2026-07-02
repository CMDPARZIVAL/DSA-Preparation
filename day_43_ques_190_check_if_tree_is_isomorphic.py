# ============================================================
# Day   : 43
# Ques  : 190
# Topic : Binary Trees
# Title : Check if Tree is Isomorphic
# Time Complexity  : O(min(M, N))
# Space Complexity : O(min(H1, H2))
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def isIsomorphic(self, root1: TreeNode, root2: TreeNode) -> bool:
        if not root1 and not root2: return True
        if not root1 or not root2: return False
        if root1.val != root2.val: return False
        # Either normal or swapped children match
        return ((self.isIsomorphic(root1.left, root2.left) and
                 self.isIsomorphic(root1.right, root2.right)) or
                (self.isIsomorphic(root1.left, root2.right) and
                 self.isIsomorphic(root1.right, root2.left)))

if __name__ == "__main__":
    sol = Solution()
    t1 = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    t2 = TreeNode(1, TreeNode(3), TreeNode(2, TreeNode(5), TreeNode(4)))
    print(f"Optimal solution for 'Check if Tree is Isomorphic' executed.")
    print(sol.isIsomorphic(t1, t2))
