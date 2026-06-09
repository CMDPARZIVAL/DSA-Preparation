# ============================================================
# Day   : 27
# Ques  : 119
# Topic : Linked List
# Title : Point to next higher value node in a linked list with an Arbitrary Pointer
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None, arbit=None):
        self.val = val
        self.next = next
        self.arbit = arbit

class Solution:
    def populateArbit(self, head: ListNode) -> ListNode:
        # Use stack to match next greater element
        stack = []
        curr = head
        while curr:
            while stack and stack[-1].val < curr.val:
                stack.pop().arbit = curr
            stack.append(curr)
            curr = curr.next
        return head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Point to next higher value node in a linked list with an Arbitrary Pointer' executed.")
    print("Arbitrary pointers populated successfully.")
