# ============================================================
# Day   : 49
# Ques  : 220
# Topic : Binary Search Trees
# Title : Delete Node in a BST
# Time Complexity  : O(H)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def deleteNode(self, root: TreeNode, key: int) -> TreeNode:
        if not root: return None
        if key < root.val:
            root.left = self.deleteNode(root.left, key)
        elif key > root.val:
            root.right = self.deleteNode(root.right, key)
        else:
            if not root.left: return root.right
            if not root.right: return root.left
            # Find inorder successor (min of right subtree)
            succ = root.right
            while succ.left: succ = succ.left
            root.val = succ.val
            root.right = self.deleteNode(root.right, succ.val)
        return root

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(5, TreeNode(3, TreeNode(2), TreeNode(4)), TreeNode(6, None, TreeNode(7)))
    sol.deleteNode(root, 3)
    print(f"Optimal solution for 'Delete Node in a BST' executed.")
    print("Node deleted successfully.")
