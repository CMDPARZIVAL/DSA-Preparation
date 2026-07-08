# ============================================================
# Day   : 48
# Ques  : 213
# Topic : Binary Search Trees
# Title : Minimum element in BST
# Time Complexity  : O(H)
# Space Complexity : O(1)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def minValueNode(self, root: TreeNode) -> int:
        # Leftmost node in BST has the minimum value
        curr = root
        while curr.left:
            curr = curr.left
        return curr.val

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(7))
    print(f"Optimal solution for 'Minimum element in BST' executed.")
    print(sol.minValueNode(root))
