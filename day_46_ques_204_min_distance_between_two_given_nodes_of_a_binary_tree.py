# ============================================================
# Day   : 46
# Ques  : 204
# Topic : Binary Trees
# Title : Min distance between two given nodes of a Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def findDist(self, root: TreeNode, a: int, b: int) -> int:
        def lca(node, a, b):
            if not node or node.val == a or node.val == b: return node
            left = lca(node.left, a, b)
            right = lca(node.right, a, b)
            return node if left and right else left or right

        def dist(node, target):
            if not node: return -1
            if node.val == target: return 0
            left = dist(node.left, target)
            if left >= 0: return left + 1
            right = dist(node.right, target)
            if right >= 0: return right + 1
            return -1

        ancestor = lca(root, a, b)
        return dist(ancestor, a) + dist(ancestor, b)

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))
    print(f"Optimal solution for 'Min distance between two given nodes of a Binary Tree' executed.")
    print(sol.findDist(root, 4, 5))
