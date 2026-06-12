# ============================================================
# Day   : 29
# Ques  : 124
# Topic : Linked List
# Title : Quicksort on singly-linked list
# Time Complexity  : O(N log N) average
# Space Complexity : O(log N)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def quickSort(self, head: ListNode) -> ListNode:
        def getTail(node):
            while node.next:
                node = node.next
            return node

        def partition(head, end):
            pivot = end
            prev = cur = head
            tail = pivot
            while cur != pivot:
                if cur.val <= pivot.val:
                    prev.val, cur.val = cur.val, prev.val
                    prev = prev.next
                cur = cur.next
            prev.val, pivot.val = pivot.val, prev.val
            return prev

        def qs(head, end):
            if not head or head is end:
                return
            pivot = partition(head, end)
            qs(head, pivot)
            qs(pivot.next, getTail(head) if pivot.next else None)

        if head:
            tail = getTail(head)
            qs(head, tail)
        return head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Quicksort on singly-linked list' executed.")
    head = ListNode(3, ListNode(1, ListNode(4, ListNode(1, ListNode(5)))))
    result = sol.quickSort(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
