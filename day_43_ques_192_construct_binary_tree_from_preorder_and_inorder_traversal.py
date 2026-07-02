# ============================================================
# Day   : 43
# Ques  : 192
# Topic : Binary Trees
# Title : Construct Binary Tree from Preorder and Inorder Traversal
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode:
        # Hash map for O(1) inorder index lookup
        idx_map = {val: i for i, val in enumerate(inorder)}
        pre_idx = [0]

        def build(lo, hi):
            if lo > hi: return None
            root_val = preorder[pre_idx[0]]
            pre_idx[0] += 1
            node = TreeNode(root_val)
            mid = idx_map[root_val]
            node.left = build(lo, mid - 1)
            node.right = build(mid + 1, hi)
            return node

        return build(0, len(inorder) - 1)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Construct Binary Tree from Preorder and Inorder Traversal' executed.")
    root = sol.buildTree([3,9,20,15,7], [9,3,15,20,7])
    print("Tree constructed successfully.")
