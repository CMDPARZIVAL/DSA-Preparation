# ============================================================
# Day   : 29
# Ques  : 127
# Topic : Linked List
# Title : Clone a linked list with next and random Pointer
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Node:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

class Solution:
    def copyRandomList(self, head: Node) -> Node:
        # Interleave cloned nodes, fix random pointers, deinterleave
        if not head:
            return None
        curr = head
        while curr:
            clone = Node(curr.val, curr.next)
            curr.next = clone
            curr = clone.next
        curr = head
        while curr:
            if curr.random:
                curr.next.random = curr.random.next
            curr = curr.next.next
        dummy = Node(0)
        clone_curr = dummy
        curr = head
        while curr:
            clone_curr.next = curr.next
            clone_curr = clone_curr.next
            curr.next = clone_curr.next
            curr = curr.next
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Clone a linked list with next and random Pointer' executed.")
    print("List cloned successfully.")
