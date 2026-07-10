# ============================================================
# Day   : 50
# Ques  : 224
# Topic : Binary Search Trees
# Title : Populate Inorder Successor for all Nodes
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None, next=None):
        self.val = val; self.left = left; self.right = right; self.next = next

class Solution:
    def populateNext(self, root: TreeNode) -> None:
        # Reverse in-order: right -> node -> left; track previous
        self.prev = None

        def reverseInorder(node):
            if not node: return
            reverseInorder(node.right)
            node.next = self.prev
            self.prev = node
            reverseInorder(node.left)

        reverseInorder(root)

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(10, TreeNode(8, TreeNode(5), TreeNode(3)), TreeNode(12))
    sol.populateNext(root)
    print(f"Optimal solution for 'Populate Inorder Successor for all Nodes' executed.")
    print("Inorder successors populated.")
