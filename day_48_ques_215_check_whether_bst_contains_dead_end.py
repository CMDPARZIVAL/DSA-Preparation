# ============================================================
# Day   : 48
# Ques  : 215
# Topic : Binary Search Trees
# Title : Check whether BST contains Dead End
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def isDeadEnd(self, root: TreeNode) -> bool:
        # Collect all leaf values and all node values; check if leaf == neighbor
        leaves, nodes = set(), set([0])

        def dfs(node):
            if not node: return
            nodes.add(node.val)
            if not node.left and not node.right:
                leaves.add(node.val)
            dfs(node.left); dfs(node.right)

        dfs(root)
        for leaf in leaves:
            if (leaf - 1) in nodes and (leaf + 1) in nodes:
                return True
        return False

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(8, TreeNode(5, TreeNode(2, TreeNode(1), None), TreeNode(6)), TreeNode(11))
    print(f"Optimal solution for 'Check whether BST contains Dead End' executed.")
    print(sol.isDeadEnd(root))
