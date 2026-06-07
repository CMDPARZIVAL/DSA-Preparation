# ============================================================
# Day   : 25
# Ques  : 108
# Topic : Linked List
# Title : Sort a linked list of 0s-1s-or-2s
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        # Count 0s, 1s, 2s then overwrite node values
        count = [0, 0, 0]
        curr = head
        while curr:
            count[curr.val] += 1
            curr = curr.next
        curr = head
        for val in range(3):
            for _ in range(count[val]):
                curr.val = val
                curr = curr.next
        return head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Sort a linked list of 0s-1s-or-2s' executed.")
    head = ListNode(1, ListNode(2, ListNode(0, ListNode(1))))
    result = sol.sortList(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
