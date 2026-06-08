# ============================================================
# Day   : 26
# Ques  : 115
# Topic : Linked List
# Title : Linked list in zig-zag fashion
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def zigzag(self, head: ListNode) -> ListNode:
        # Alternate swapping: ensure a<b for even positions, a>b for odd
        flag = True
        curr = head
        while curr and curr.next:
            if flag:
                if curr.val > curr.next.val:
                    curr.val, curr.next.val = curr.next.val, curr.val
            else:
                if curr.val < curr.next.val:
                    curr.val, curr.next.val = curr.next.val, curr.val
            flag = not flag
            curr = curr.next
        return head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Linked list in zig-zag fashion' executed.")
    head = ListNode(4, ListNode(3, ListNode(7, ListNode(8, ListNode(6, ListNode(2, ListNode(1)))))))
    result = sol.zigzag(head)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
