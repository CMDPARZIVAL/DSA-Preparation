# ============================================================
# Day   : 52
# Ques  : 231
# Topic : Binary Search Trees
# Title : Largest BST in a Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def largestBST(self, root: TreeNode) -> int:
        # Returns (is_bst, min_val, max_val, bst_size)
        self.max_size = 0

        def solve(node):
            if not node:
                return True, float("inf"), float("-inf"), 0
            lv, lmin, lmax, lsz = solve(node.left)
            rv, rmin, rmax, rsz = solve(node.right)
            if lv and rv and lmax < node.val < rmin:
                size = lsz + rsz + 1
                self.max_size = max(self.max_size, size)
                return True, min(lmin, node.val), max(rmax, node.val), size
            return False, 0, 0, 0

        solve(root)
        return self.max_size

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(50, TreeNode(30, TreeNode(5), TreeNode(20)), TreeNode(60, TreeNode(45), TreeNode(70, TreeNode(65), TreeNode(80))))
    print(f"Optimal solution for 'Largest BST in a Binary Tree' executed.")
    print(sol.largestBST(root))
