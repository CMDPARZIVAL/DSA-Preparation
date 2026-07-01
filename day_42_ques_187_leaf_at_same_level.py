# ============================================================
# Day   : 42
# Ques  : 187
# Topic : Binary Trees
# Title : Leaf at same level
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def checkLeafLevel(self, root: TreeNode) -> bool:
        leaf_level = [None]
        def dfs(node, level):
            if not node: return True
            if not node.left and not node.right:
                if leaf_level[0] is None:
                    leaf_level[0] = level
                    return True
                return leaf_level[0] == level
            return dfs(node.left, level + 1) and dfs(node.right, level + 1)
        return dfs(root, 0)

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))
    print(f"Optimal solution for 'Leaf at same level' executed.")
    print(sol.checkLeafLevel(root))
