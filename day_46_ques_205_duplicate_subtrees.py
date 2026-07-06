# ============================================================
# Day   : 46
# Ques  : 205
# Topic : Binary Trees
# Title : Duplicate Subtrees
# Time Complexity  : O(N^2)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def findDuplicateSubtrees(self, root: TreeNode) -> list[TreeNode]:
        seen = {}
        result = []

        def postorder(node):
            if not node: return "$"
            key = f"{node.val},{postorder(node.left)},{postorder(node.right)}"
            seen[key] = seen.get(key, 0) + 1
            if seen[key] == 2:
                result.append(node)
            return key

        postorder(root)
        return result

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(2, TreeNode(1), TreeNode(1))
    dups = sol.findDuplicateSubtrees(root)
    print(f"Optimal solution for 'Duplicate Subtrees' executed.")
    print(f"Duplicates: {[d.val for d in dups]}")
