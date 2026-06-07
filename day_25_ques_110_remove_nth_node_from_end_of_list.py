# ============================================================
# Day   : 25
# Ques  : 110
# Topic : Linked List
# Title : Remove nth node from end of list
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        # Two-pointer: fast pointer n steps ahead
        dummy = ListNode(0)
        dummy.next = head
        fast = slow = dummy
        for _ in range(n + 1):
            fast = fast.next
        while fast:
            fast = fast.next
            slow = slow.next
        slow.next = slow.next.next
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Remove nth node from end of list' executed.")
    head = ListNode(1, ListNode(2, ListNode(3, ListNode(4, ListNode(5)))))
    result = sol.removeNthFromEnd(head, 2)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
