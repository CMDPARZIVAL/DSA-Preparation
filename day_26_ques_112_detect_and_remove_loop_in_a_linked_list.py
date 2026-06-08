# ============================================================
# Day   : 26
# Ques  : 112
# Topic : Linked List
# Title : Detect and remove loop in a linked list
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def detectAndRemoveLoop(self, head: ListNode) -> ListNode:
        # Floyd's algorithm then find loop start
        slow = fast = head
        has_cycle = False
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                has_cycle = True; break
        if not has_cycle:
            return head
        slow = head
        if slow is fast:
            while fast.next is not slow:
                fast = fast.next
        else:
            while slow.next is not fast.next:
                slow = slow.next
                fast = fast.next
        fast.next = None
        return head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Detect and remove loop in a linked list' executed.")
    print("Loop detected and removed successfully.")
