# ============================================================
# Day   : 24
# Ques  : 104
# Topic : Linked List
# Title : Linked List Cycle
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        # Floyd's tortoise-and-hare algorithm
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Linked List Cycle' executed.")
    n1 = ListNode(3); n2 = ListNode(2); n3 = ListNode(0); n4 = ListNode(-4)
    n1.next = n2; n2.next = n3; n3.next = n4; n4.next = n2
    print(sol.hasCycle(n1))
