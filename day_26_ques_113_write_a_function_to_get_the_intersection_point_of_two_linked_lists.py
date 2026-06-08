# ============================================================
# Day   : 26
# Ques  : 113
# Topic : Linked List
# Title : Write a Function to get the Intersection Point of two Linked Lists
# Time Complexity  : O(M + N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        # Two-pointer: switch to other head when reaching end
        a, b = headA, headB
        while a is not b:
            a = a.next if a else headB
            b = b.next if b else headA
        return a

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Write a Function to get the Intersection Point of two Linked Lists' executed.")
    common = ListNode(8, ListNode(4, ListNode(5)))
    l1 = ListNode(4, ListNode(1, common))
    l2 = ListNode(5, ListNode(6, ListNode(1, common)))
    print(sol.getIntersectionNode(l1, l2).val)
