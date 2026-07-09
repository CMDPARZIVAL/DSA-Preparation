# ============================================================
# Day   : 49
# Ques  : 219
# Topic : Binary Search Trees
# Title : Kth Smallest Element in a BST
# Time Complexity  : O(H + K)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def kthSmallest(self, root: TreeNode, k: int) -> int:
        # Iterative in-order traversal
        stack = []
        curr = root
        while stack or curr:
            while curr:
                stack.append(curr); curr = curr.left
            curr = stack.pop()
            k -= 1
            if k == 0: return curr.val
            curr = curr.right
        return -1

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(1, None, TreeNode(2)), TreeNode(4))
    print(f"Optimal solution for 'Kth Smallest Element in a BST' executed.")
    print(sol.kthSmallest(root, 1))
