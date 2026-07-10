# ============================================================
# Day   : 50
# Ques  : 221
# Topic : Binary Search Trees
# Title : Flatten BST to sorted list
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def flattenBST(self, root: TreeNode) -> TreeNode:
        # In-order traversal gives sorted order; build a right-linked list
        dummy = TreeNode(0)
        prev = [dummy]

        def inorder(node):
            if not node: return
            inorder(node.left)
            node.left = None
            prev[0].right = node
            prev[0] = node
            inorder(node.right)

        inorder(root)
        return dummy.right

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(7))
    result = sol.flattenBST(root)
    vals = []
    while result:
        vals.append(result.val); result = result.right
    print(f"Optimal solution for 'Flatten BST to sorted list' executed.")
    print(vals)
