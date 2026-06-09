# ============================================================
# Day   : 27
# Ques  : 118
# Topic : Linked List
# Title : Segregate even and odd Elements in a Linked List
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def segregateEvenOdd(self, head: ListNode) -> ListNode:
        # Maintain separate even and odd lists, connect at end
        even_dummy = ListNode(0)
        odd_dummy = ListNode(0)
        even = even_dummy
        odd = odd_dummy
        curr = head
        while curr:
            if curr.val % 2 == 0:
                even.next = curr; even = even.next
            else:
                odd.next = curr; odd = odd.next
            curr = curr.next
        odd.next = None
        even.next = odd_dummy.next
        return even_dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Segregate even and odd Elements in a Linked List' executed.")
    head = ListNode(17, ListNode(15, ListNode(8, ListNode(12, ListNode(10, ListNode(5, ListNode(4, ListNode(1, ListNode(7, ListNode(6))))))))))
    result = sol.segregateEvenOdd(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
