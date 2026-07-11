# ============================================================
# Day   : 51
# Ques  : 228
# Topic : Binary Search Trees
# Title : Replace every element
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def replaceWithLargerValues(self, root: TreeNode) -> TreeNode:
        # Reverse in-order (right -> node -> left); accumulate running sum
        self.running_sum = 0

        def reverseInorder(node):
            if not node: return
            reverseInorder(node.right)
            self.running_sum += node.val
            node.val = self.running_sum
            reverseInorder(node.left)

        reverseInorder(root)
        return root

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(4, TreeNode(1, TreeNode(0), TreeNode(2, None, TreeNode(3))), TreeNode(6, TreeNode(5), TreeNode(7, None, TreeNode(8))))
    sol.replaceWithLargerValues(root)
    print(f"Optimal solution for 'Replace every element' executed.")
    print("Elements replaced with cumulative sum of larger nodes.")
