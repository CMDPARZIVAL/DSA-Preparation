# ============================================================
# Day   : 24
# Ques  : 106
# Topic : Linked List
# Title : Delete without Head node
# Time Complexity  : O(1)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def deleteNode(self, node: ListNode) -> None:
        # Copy next node's value and skip the next node
        node.val = node.next.val
        node.next = node.next.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Delete without Head node' executed.")
    n1 = ListNode(1); n2 = ListNode(2); n3 = ListNode(3); n4 = ListNode(4)
    n1.next = n2; n2.next = n3; n3.next = n4
    sol.deleteNode(n2)
    vals = []
    curr = n1
    while curr:
        vals.append(curr.val); curr = curr.next
    print(vals)
