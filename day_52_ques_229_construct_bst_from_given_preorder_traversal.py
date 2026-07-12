# ============================================================
# Day   : 52
# Ques  : 229
# Topic : Binary Search Trees
# Title : Construct BST from given preorder traversal
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def bstFromPreorder(self, preorder: list[int]) -> TreeNode:
        # Use stack; maintain invariant of upper bound for current node
        root = TreeNode(preorder[0])
        stack = [root]
        for val in preorder[1:]:
            node = TreeNode(val)
            if val < stack[-1].val:
                stack[-1].left = node
            else:
                parent = None
                while stack and stack[-1].val < val:
                    parent = stack.pop()
                parent.right = node
            stack.append(node)
        return root

if __name__ == "__main__":
    sol = Solution()
    root = sol.bstFromPreorder([8, 5, 1, 7, 10, 12])
    print(f"Optimal solution for 'Construct BST from given preorder traversal' executed.")
    print(f"Root: {root.val}, Left: {root.left.val}, Right: {root.right.val}")
