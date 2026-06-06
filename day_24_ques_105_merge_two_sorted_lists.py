# ============================================================
# Day   : 24
# Ques  : 105
# Topic : Linked List
# Title : Merge Two Sorted Lists
# Time Complexity  : O(N + M)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeTwoLists(self, l1: ListNode, l2: ListNode) -> ListNode:
        # Dummy head trick for clean pointer manipulation
        dummy = ListNode(0)
        curr = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                curr.next = l1; l1 = l1.next
            else:
                curr.next = l2; l2 = l2.next
            curr = curr.next
        curr.next = l1 or l2
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Merge Two Sorted Lists' executed.")
    l1 = ListNode(1, ListNode(2, ListNode(4)))
    l2 = ListNode(1, ListNode(3, ListNode(4)))
    merged = sol.mergeTwoLists(l1, l2)
    vals = []
    while merged:
        vals.append(merged.val); merged = merged.next
    print(vals)
