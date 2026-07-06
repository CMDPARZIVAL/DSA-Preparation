# ============================================================
# Day   : 46
# Ques  : 206
# Topic : Binary Trees
# Title : Kth ancestor of a node in binary tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def kthAncestor(self, root: TreeNode, node: int, k: int) -> int:
        self.ans = -1

        def dfs(curr) -> int:
            if not curr: return 0
            if curr.val == node: return 1
            left = dfs(curr.left)
            if left:
                if left == k: self.ans = curr.val
                return left + 1
            right = dfs(curr.right)
            if right:
                if right == k: self.ans = curr.val
                return right + 1
            return 0

        dfs(root)
        return self.ans

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
    print(f"Optimal solution for 'Kth ancestor of a node in binary tree' executed.")
    print(sol.kthAncestor(root, 5, 2))
