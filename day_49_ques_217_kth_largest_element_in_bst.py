# ============================================================
# Day   : 49
# Ques  : 217
# Topic : Binary Search Trees
# Title : Kth largest element in BST
# Time Complexity  : O(H + K)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def kthLargest(self, root: TreeNode, k: int) -> int:
        # Reverse in-order traversal (right -> root -> left)
        self.k = k
        self.result = -1

        def reverse_inorder(node):
            if not node or self.k == 0: return
            reverse_inorder(node.right)
            self.k -= 1
            if self.k == 0:
                self.result = node.val; return
            reverse_inorder(node.left)

        reverse_inorder(root)
        return self.result

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(7, TreeNode(6), TreeNode(8)))
    print(f"Optimal solution for 'Kth largest element in BST' executed.")
    print(sol.kthLargest(root, 3))
