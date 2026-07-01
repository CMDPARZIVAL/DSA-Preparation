# ============================================================
# Day   : 42
# Ques  : 183
# Topic : Binary Trees
# Title : Left View of Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def leftView(self, root: TreeNode) -> list[int]:
        result = []
        def dfs(node, level):
            if not node: return
            if level == len(result):
                result.append(node.val)
            dfs(node.left, level + 1)
            dfs(node.right, level + 1)
        dfs(root, 0)
        return result

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, None, TreeNode(4)), TreeNode(3))
    print(f"Optimal solution for 'Left View of Binary Tree' executed.")
    print(sol.leftView(root))
