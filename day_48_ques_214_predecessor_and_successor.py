# ============================================================
# Day   : 48
# Ques  : 214
# Topic : Binary Search Trees
# Title : Predecessor and Successor
# Time Complexity  : O(H)
# Space Complexity : O(1)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def findPreSuc(self, root: TreeNode, key: int) -> tuple[int, int]:
        predecessor = successor = None
        curr = root
        while curr:
            if curr.val < key:
                predecessor = curr
                curr = curr.right
            elif curr.val > key:
                successor = curr
                curr = curr.left
            else:
                if curr.left:
                    tmp = curr.left
                    while tmp.right: tmp = tmp.right
                    predecessor = tmp
                if curr.right:
                    tmp = curr.right
                    while tmp.left: tmp = tmp.left
                    successor = tmp
                break
        return (predecessor.val if predecessor else -1,
                successor.val if successor else -1)

if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(20, TreeNode(8, TreeNode(4), TreeNode(12, TreeNode(10), TreeNode(14))), TreeNode(22))
    print(f"Optimal solution for 'Predecessor and Successor' executed.")
    print(sol.findPreSuc(root, 8))
