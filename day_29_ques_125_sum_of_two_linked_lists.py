# ============================================================
# Day   : 29
# Ques  : 125
# Topic : Linked List
# Title : Sum of two linked lists
# Time Complexity  : O(M + N)
# Space Complexity : O(max(M, N))
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        # Simulate digit-by-digit addition with carry
        dummy = ListNode(0)
        curr = dummy
        carry = 0
        while l1 or l2 or carry:
            val = carry
            if l1: val += l1.val; l1 = l1.next
            if l2: val += l2.val; l2 = l2.next
            carry, digit = divmod(val, 10)
            curr.next = ListNode(digit)
            curr = curr.next
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Sum of two linked lists' executed.")
    l1 = ListNode(2, ListNode(4, ListNode(3)))
    l2 = ListNode(5, ListNode(6, ListNode(4)))
    result = sol.addTwoNumbers(l1, l2)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
