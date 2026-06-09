# ============================================================
# Day   : 27
# Ques  : 117
# Topic : Linked List
# Title : Delete nodes which have a greater value on right side
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def compute(self, head: ListNode) -> ListNode:
        # Reverse, keep only increasing elements, reverse again
        def reverse(node):
            prev = None
            curr = node
            while curr:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt
            return prev

        head = reverse(head)
        curr = head
        while curr and curr.next:
            if curr.val > curr.next.val:
                curr.next = curr.next.next
            else:
                curr = curr.next
        return reverse(head)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Delete nodes which have a greater value on right side' executed.")
    head = ListNode(12, ListNode(15, ListNode(10, ListNode(11, ListNode(5, ListNode(6, ListNode(2, ListNode(3))))))))
    result = sol.compute(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
