# ============================================================
# Day   : 47
# Ques  : 208
# Topic : Binary Trees
# Title : Serialize and Deserialize Binary Tree
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Codec:
    def serialize(self, root: TreeNode) -> str:
        if not root: return ""
        result, q = [], deque([root])
        while q:
            node = q.popleft()
            if node:
                result.append(str(node.val))
                q.append(node.left); q.append(node.right)
            else:
                result.append("null")
        return ",".join(result)

    def deserialize(self, data: str) -> TreeNode:
        if not data: return None
        vals = deque(data.split(","))
        root = TreeNode(int(vals.popleft()))
        q = deque([root])
        while q:
            node = q.popleft()
            left_val = vals.popleft()
            right_val = vals.popleft()
            if left_val != "null":
                node.left = TreeNode(int(left_val)); q.append(node.left)
            if right_val != "null":
                node.right = TreeNode(int(right_val)); q.append(node.right)
        return root

class Solution:
    pass

if __name__ == "__main__":
    codec = Codec()
    root = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    serialized = codec.serialize(root)
    print(f"Optimal solution for 'Serialize and Deserialize Binary Tree' executed.")
    print(f"Serialized: {serialized}")
    deserialized = codec.deserialize(serialized)
    print(f"Deserialized root val: {deserialized.val}")
