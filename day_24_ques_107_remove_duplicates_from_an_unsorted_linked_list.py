# ============================================================
# Day   : 24
# Ques  : 107
# Topic : Linked List
# Title : Remove duplicates from an unsorted linked list
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def removeDuplicates(self, head: ListNode) -> ListNode:
        # Hash set to track seen values
        seen = set()
        dummy = ListNode(0)
        dummy.next = head
        prev, curr = dummy, head
        while curr:
            if curr.val in seen:
                prev.next = curr.next
            else:
                seen.add(curr.val)
                prev = curr
            curr = curr.next
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Remove duplicates from an unsorted linked list' executed.")
    head = ListNode(12, ListNode(11, ListNode(12, ListNode(21, ListNode(41, ListNode(43, ListNode(21)))))))
    result = sol.removeDuplicates(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
