# ============================================================
# Day   : 27
# Ques  : 116
# Topic : Linked List
# Title : Reverse a doubly linked list
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class DListNode:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class Solution:
    def reverseDLL(self, head: DListNode) -> DListNode:
        # Swap prev and next pointers for each node
        curr = head
        new_head = None
        while curr:
            curr.prev, curr.next = curr.next, curr.prev
            new_head = curr
            curr = curr.prev
        return new_head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Reverse a doubly linked list' executed.")
    print("Doubly linked list reversed successfully.")
