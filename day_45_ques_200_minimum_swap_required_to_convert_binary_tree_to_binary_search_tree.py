# ============================================================
# Day   : 45
# Ques  : 200
# Topic : Binary Trees
# Title : Minimum swap required to convert binary tree to binary search tree
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def minSwaps(self, root: TreeNode) -> int:
        # Inorder traversal gives current order; sort to get target; count swaps
        inorder = []
        def dfs(node):
            if not node: return
            dfs(node.left)
            inorder.append(node.val)
            dfs(node.right)
        dfs(root)
        n = len(inorder)
        sorted_vals = sorted(inorder)
        pos = {val: i for i, val in enumerate(inorder)}
        swaps = 0
        for i in range(n):
            while inorder[i] != sorted_vals[i]:
                j = pos[sorted_vals[i]]
                pos[inorder[i]] = j
                inorder[i], inorder[j] = inorder[j], inorder[i]
                swaps += 1
        return swaps

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(5, TreeNode(6, TreeNode(7), TreeNode(8)), TreeNode(9, TreeNode(10), TreeNode(11)))
    print(f"Optimal solution for 'Minimum swap required to convert binary tree to binary search tree' executed.")
    print(sol.minSwaps(root))
