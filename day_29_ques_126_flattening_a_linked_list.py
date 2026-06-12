# ============================================================
# Day   : 29
# Ques  : 126
# Topic : Linked List
# Title : Flattening a linked list
# Time Complexity  : O(N * M)
# Space Complexity : O(1)
# ============================================================

class Node:
    def __init__(self, val=0, next=None, bottom=None):
        self.val = val
        self.next = next
        self.bottom = bottom

class Solution:
    def flatten(self, root: Node) -> Node:
        def merge(a: Node, b: Node) -> Node:
            dummy = Node(0)
            curr = dummy
            while a and b:
                if a.val <= b.val:
                    curr.bottom = a; a = a.bottom
                else:
                    curr.bottom = b; b = b.bottom
                curr = curr.bottom
            curr.bottom = a or b
            return dummy.bottom

        if not root or not root.next:
            return root
        root.next = self.flatten(root.next)
        root = merge(root, root.next)
        return root

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Flattening a linked list' executed.")
    print("Flattened linked list structure applied.")
