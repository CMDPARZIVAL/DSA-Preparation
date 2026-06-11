# ============================================================
# Day   : 28
# Ques  : 120
# Topic : Linked List
# Title : Rearrange a given linked list in place
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def rearrange(self, head: ListNode) -> ListNode:
        # Find mid, reverse second half, interleave
        if not head or not head.next:
            return head
        slow = fast = head
        while fast.next and fast.next.next:
            slow = slow.next; fast = fast.next.next
        second = slow.next
        slow.next = None
        prev, curr = None, second
        while curr:
            nxt = curr.next; curr.next = prev; prev = curr; curr = nxt
        second = prev
        first = head
        while second:
            tmp1, tmp2 = first.next, second.next
            first.next = second; second.next = tmp1
            first = tmp1; second = tmp2
        return head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Rearrange a given linked list in place' executed.")
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    result = sol.rearrange(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
