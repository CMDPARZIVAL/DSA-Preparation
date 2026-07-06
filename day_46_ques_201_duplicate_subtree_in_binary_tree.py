# ============================================================
# Day   : 46
# Ques  : 201
# Topic : Binary Trees
# Title : Duplicate subtree in Binary Tree
# Time Complexity  : O(N^2)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def findDuplicateSubtrees(self, root: TreeNode) -> list[TreeNode]:
        count = {}
        result = []

        def serialize(node):
            if not node: return "#"
            key = f"{node.val},{serialize(node.left)},{serialize(node.right)}"
            count[key] = count.get(key, 0) + 1
            if count[key] == 2:
                result.append(node)
            return key

        serialize(root)
        return result

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(1, TreeNode(2, TreeNode(4), None), TreeNode(3, TreeNode(2, TreeNode(4), None), TreeNode(4)))
    dups = sol.findDuplicateSubtrees(root)
    print(f"Optimal solution for 'Duplicate subtree in Binary Tree' executed.")
    print(f"Duplicate roots: {[d.val for d in dups]}")
