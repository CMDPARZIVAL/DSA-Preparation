# ============================================================
# Day   : 51
# Ques  : 225
# Topic : Binary Search Trees
# Title : Convert Normal BST to Balanced BST
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def balanceBST(self, root: TreeNode) -> TreeNode:
        # Get sorted in-order, then build balanced BST from sorted array
        sorted_vals = []
        def inorder(node):
            if not node: return
            inorder(node.left); sorted_vals.append(node.val); inorder(node.right)
        inorder(root)

        def buildBST(lo, hi):
            if lo > hi: return None
            mid = (lo + hi) // 2
            node = TreeNode(sorted_vals[mid])
            node.left = buildBST(lo, mid - 1)
            node.right = buildBST(mid + 1, hi)
            return node

        return buildBST(0, len(sorted_vals) - 1)

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, None, TreeNode(2, None, TreeNode(3, None, TreeNode(4))))
    balanced = sol.balanceBST(root)
    print(f"Optimal solution for 'Convert Normal BST to Balanced BST' executed.")
    print(f"Balanced BST root: {balanced.val}")
