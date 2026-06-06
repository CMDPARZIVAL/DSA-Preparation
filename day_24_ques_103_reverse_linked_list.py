# ============================================================
# Day   : 24
# Ques  : 103
# Topic : Linked List
# Title : Reverse Linked List
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        # Iterative in-place reversal with three pointers
        prev = None
        curr = head
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        return prev

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Reverse Linked List' executed.")
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    rev = sol.reverseList(head)
    vals = []
    while rev:
        vals.append(rev.val); rev = rev.next
    print(vals)
