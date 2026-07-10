# ============================================================
# Day   : 50
# Ques  : 223
# Topic : Binary Search Trees
# Title : Count BST nodes that lie in a given range
# Time Complexity  : O(H + K) where K = nodes in range
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def getCount(self, root: TreeNode, lo: int, hi: int) -> int:
        if not root: return 0
        if root.val < lo: return self.getCount(root.right, lo, hi)
        if root.val > hi: return self.getCount(root.left, lo, hi)
        return 1 + self.getCount(root.left, lo, hi) + self.getCount(root.right, lo, hi)

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(10, TreeNode(5, TreeNode(4), TreeNode(7)), TreeNode(50, TreeNode(40), TreeNode(100)))
    print(f"Optimal solution for 'Count BST nodes that lie in a given range' executed.")
    print(sol.getCount(root, 6, 45))
