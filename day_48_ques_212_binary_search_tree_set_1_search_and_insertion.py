# ============================================================
# Day   : 48
# Ques  : 212
# Topic : Binary Search Trees
# Title : Binary Search Tree | Set 1 (Search and Insertion)
# Time Complexity  : O(H) average O(N) worst
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def searchBST(self, root: TreeNode, val: int) -> TreeNode:
        if not root or root.val == val: return root
        return self.searchBST(root.left if val < root.val else root.right, val)

    def insertIntoBST(self, root: TreeNode, val: int) -> TreeNode:
        if not root: return TreeNode(val)
        if val < root.val:
            root.left = self.insertIntoBST(root.left, val)
        else:
            root.right = self.insertIntoBST(root.right, val)
        return root

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(7))
    print(f"Optimal solution for 'Binary Search Tree | Set 1 (Search and Insertion)' executed.")
    print(f"Search 2: {sol.searchBST(root, 2).val}")
    sol.insertIntoBST(root, 5)
    print("Insertion done.")
