# ============================================================
# Day   : 48
# Ques  : 216
# Topic : Binary Search Trees
# Title : Binary Tree to BST
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def binaryTreeToBST(self, root: TreeNode) -> TreeNode:
        # Collect all values, sort, then fill in-order
        vals = []
        def inorder(node):
            if not node: return
            inorder(node.left); vals.append(node.val); inorder(node.right)
        inorder(root)
        vals.sort()
        self.idx = 0
        def fill(node):
            if not node: return
            fill(node.left)
            node.val = vals[self.idx]; self.idx += 1
            fill(node.right)
        fill(root)
        return root

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), None), TreeNode(3))
    sol.binaryTreeToBST(root)
    print(f"Optimal solution for 'Binary Tree to BST' executed.")
    print("Conversion complete.")
