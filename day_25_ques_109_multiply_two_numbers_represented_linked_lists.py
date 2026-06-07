# ============================================================
# Day   : 25
# Ques  : 109
# Topic : Linked List
# Title : Multiply two numbers represented linked lists
# Time Complexity  : O(M + N)
# Space Complexity : O(1)
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def multiply(self, l1: ListNode, l2: ListNode) -> int:
        MOD = 10**9 + 7
        def listToNum(head):
            num = 0
            while head:
                num = (num * 10 + head.val) % MOD
                head = head.next
            return num
        return (listToNum(l1) * listToNum(l2)) % MOD

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Multiply two numbers represented linked lists' executed.")
    l1 = ListNode(9, ListNode(4, ListNode(6)))
    l2 = ListNode(8, ListNode(0, ListNode(4)))
    print(sol.multiply(l1, l2))
