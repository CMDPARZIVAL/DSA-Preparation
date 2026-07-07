# ============================================================
# Day   : 47
# Ques  : 209
# Topic : Binary Trees
# Title : Binary Tree to DLL
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def binaryTreeToDLL(self, root: TreeNode) -> TreeNode:
        # In-order traversal converting next/prev to right/left
        self.prev = None
        self.head = None

        def inorder(node):
            if not node: return
            inorder(node.left)
            if self.prev:
                self.prev.right = node
                node.left = self.prev
            else:
                self.head = node
            self.prev = node
            inorder(node.right)

        inorder(root)
        return self.head

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(10, TreeNode(12, TreeNode(25), TreeNode(30)), TreeNode(15, TreeNode(36), None))
    head = sol.binaryTreeToDLL(root)
    vals = []
    while head:
        vals.append(head.val); head = head.right
    print(f"Optimal solution for 'Binary Tree to DLL' executed.")
    print(vals)
