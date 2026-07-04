# ============================================================
# Day   : 45
# Ques  : 198
# Topic : Binary Trees
# Title : Boundary Traversal of binary tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def boundaryTraversal(self, root: TreeNode) -> list[int]:
        if not root: return []
        result = [root.val]

        def leftBoundary(node):
            if not node or (not node.left and not node.right): return
            result.append(node.val)
            if node.left: leftBoundary(node.left)
            else: leftBoundary(node.right)

        def leaves(node):
            if not node: return
            if not node.left and not node.right:
                result.append(node.val); return
            leaves(node.left); leaves(node.right)

        def rightBoundary(node):
            if not node or (not node.left and not node.right): return
            if node.right: rightBoundary(node.right)
            else: rightBoundary(node.left)
            result.append(node.val)

        leftBoundary(root.left)
        leaves(root.left); leaves(root.right)
        rightBoundary(root.right)
        return result

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5, TreeNode(7), TreeNode(8))), TreeNode(3, TreeNode(6, TreeNode(9), TreeNode(10)), None))
    print(f"Optimal solution for 'Boundary Traversal of binary tree' executed.")
    print(sol.boundaryTraversal(root))
