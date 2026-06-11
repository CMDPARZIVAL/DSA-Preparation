# ============================================================
# Day   : 28
# Ques  : 123
# Topic : Linked List
# Title : Merge sort for linked list
# Time Complexity  : O(N log N)
# Space Complexity : O(log N)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        if not head or not head.next:
            return head
        # Find mid via slow/fast pointers
        slow, fast = head, head.next
        while fast and fast.next:
            slow = slow.next; fast = fast.next.next
        mid = slow.next
        slow.next = None
        left = self.sortList(head)
        right = self.sortList(mid)
        # Merge
        dummy = ListNode(0)
        curr = dummy
        while left and right:
            if left.val <= right.val:
                curr.next = left; left = left.next
            else:
                curr.next = right; right = right.next
            curr = curr.next
        curr.next = left or right
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Merge sort for linked list' executed.")
    head = ListNode(4, ListNode(2, ListNode(1, ListNode(3))))
    result = sol.sortList(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
