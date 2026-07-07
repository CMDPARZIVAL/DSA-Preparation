# ============================================================
# Day   : 47
# Ques  : 207
# Topic : Binary Trees
# Title : Binary Tree Maximum Path Sum
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode) -> int:
        self.max_sum = float("-inf")

        def gain(node):
            if not node: return 0
            left_gain = max(gain(node.left), 0)
            right_gain = max(gain(node.right), 0)
            self.max_sum = max(self.max_sum, node.val + left_gain + right_gain)
            return node.val + max(left_gain, right_gain)

        gain(root)
        return self.max_sum

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    print(f"Optimal solution for 'Binary Tree Maximum Path Sum' executed.")
    print(sol.maxPathSum(root))
