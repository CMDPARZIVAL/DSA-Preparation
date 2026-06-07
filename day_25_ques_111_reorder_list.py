# ============================================================
# Day   : 25
# Ques  : 111
# Topic : Linked List
# Title : Reorder List
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: ListNode) -> None:
        # Find mid, reverse second half, merge both halves
        if not head or not head.next:
            return
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        # Reverse second half
        prev, curr = None, slow.next
        slow.next = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # Merge
        first, second = head, prev
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second
            second.next = tmp1
            first, second = tmp1, tmp2

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Reorder List' executed.")
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
    sol.reorderList(head)
    vals = []
    while head:
        vals.append(head.val); head = head.next
    print(vals)
