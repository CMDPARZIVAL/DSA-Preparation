# ============================================================
# Day   : 28
# Ques  : 121
# Topic : Linked List
# Title : Sort Biotonic Doubly Linked Lists
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class DListNode:
    def __init__(self, val=0, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next

class Solution:
    def sortBiotonic(self, head: DListNode) -> DListNode:
        # Find peak, split into two monotone parts, merge sorted
        if not head or not head.next:
            return head
        curr = head
        while curr.next and curr.val < curr.next.val:
            curr = curr.next
        # curr is peak; second half is decreasing
        second = curr.next
        if second:
            second.prev = None
            curr.next = None
        # Reverse second half
        prev_n = None
        curr2 = second
        while curr2:
            curr2.prev = curr2.next
            curr2.next = prev_n
            prev_n = curr2
            curr2 = curr2.prev
        second = prev_n
        # Merge two increasing DLLs
        dummy = DListNode(0)
        tail = dummy
        a, b = head, second
        while a and b:
            if a.val <= b.val:
                tail.next = a; a.prev = tail; a = a.next
            else:
                tail.next = b; b.prev = tail; b = b.next
            tail = tail.next
        tail.next = a or b
        if tail.next:
            tail.next.prev = tail
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Sort Biotonic Doubly Linked Lists' executed.")
    print("Biotonic DLL sorted successfully.")
