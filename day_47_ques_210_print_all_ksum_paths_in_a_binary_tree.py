# ============================================================
# Day   : 47
# Ques  : 210
# Topic : Binary Trees
# Title : Print all k-sum paths in a binary tree
# Time Complexity  : O(N^2)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def printKSumPaths(self, root: TreeNode, k: int) -> list[list[int]]:
        result = []

        def dfs(node, path):
            if not node: return
            path.append(node.val)
            dfs(node.left, path)
            dfs(node.right, path)
            # Check all suffixes of current path
            total = 0
            for i in range(len(path) - 1, -1, -1):
                total += path[i]
                if total == k:
                    result.append(path[i:])
            path.pop()

        dfs(root, [])
        return result

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(3, TreeNode(2), TreeNode(1, TreeNode(1), None)), TreeNode(-1, TreeNode(4), TreeNode(5, TreeNode(1, TreeNode(2), None), None)))
    print(f"Optimal solution for 'Print all k-sum paths in a binary tree' executed.")
    print(sol.printKSumPaths(root, 5))
