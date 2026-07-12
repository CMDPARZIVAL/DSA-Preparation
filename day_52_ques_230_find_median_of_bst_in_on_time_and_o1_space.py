# ============================================================
# Day   : 52
# Ques  : 230
# Topic : Binary Search Trees
# Title : Find median of BST in O(n) time and O(1) space
# Time Complexity  : O(N)
# Space Complexity : O(H) for recursion stack
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def findMedian(self, root: TreeNode) -> float:
        # Count total nodes, then in-order traverse to find median
        def countNodes(node):
            if not node: return 0
            return 1 + countNodes(node.left) + countNodes(node.right)

        n = countNodes(root)
        self.count = 0
        self.prev = None
        self.ans = 0.0

        def inorder(node):
            if not node or self.count > (n // 2) + 1: return
            inorder(node.left)
            self.count += 1
            if n % 2 == 1 and self.count == (n + 1) // 2:
                self.ans = float(node.val)
            elif n % 2 == 0:
                if self.count == n // 2:
                    self.prev = node.val
                elif self.count == n // 2 + 1:
                    self.ans = (self.prev + node.val) / 2.0
            inorder(node.right)

        inorder(root)
        return self.ans

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(6, TreeNode(3, TreeNode(1), TreeNode(4)), TreeNode(7, None, TreeNode(8)))
    print(f"Optimal solution for 'Find median of BST in O(n) time and O(1) space' executed.")
    print(sol.findMedian(root))
