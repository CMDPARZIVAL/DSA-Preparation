# ============================================================
# Day   : 51
# Ques  : 226
# Topic : Binary Search Trees
# Title : Merge two BSTs
# Time Complexity  : O(M + N)
# Space Complexity : O(M + N)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def mergeTwoBSTs(self, root1: TreeNode, root2: TreeNode) -> list[int]:
        # In-order traverse both and merge sorted arrays
        def inorder(node, arr):
            if not node: return
            inorder(node.left, arr); arr.append(node.val); inorder(node.right, arr)

        arr1, arr2 = [], []
        inorder(root1, arr1); inorder(root2, arr2)
        # Merge two sorted arrays
        merged = []
        i = j = 0
        while i < len(arr1) and j < len(arr2):
            if arr1[i] <= arr2[j]: merged.append(arr1[i]); i += 1
            else: merged.append(arr2[j]); j += 1
        merged.extend(arr1[i:]); merged.extend(arr2[j:])
        return merged

if __name__ == "__main__":
    sol = Solution()
    root1 = TreeNode(2, TreeNode(1), TreeNode(4))
    root2 = TreeNode(3, TreeNode(0), TreeNode(5))
    print(f"Optimal solution for 'Merge two BSTs' executed.")
    print(sol.mergeTwoBSTs(root1, root2))
