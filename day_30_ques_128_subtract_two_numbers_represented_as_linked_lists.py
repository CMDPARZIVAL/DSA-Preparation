# ============================================================
# Day   : 30
# Ques  : 128
# Topic : Linked List
# Title : Subtract two numbers represented as linked lists
# Time Complexity  : O(M + N)
# Space Complexity : O(max(M, N))
# ============================================================

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def subtract(self, l1: ListNode, l2: ListNode) -> ListNode:
        def toNum(head):
            num = 0
            while head:
                num = num * 10 + head.val
                head = head.next
            return num

        def toList(n):
            if n == 0:
                return ListNode(0)
            nodes = []
            while n > 0:
                nodes.append(ListNode(n % 10))
                n //= 10
            head = None
            for node in nodes:
                node.next = head
                head = node
            return head

        n1, n2 = toNum(l1), toNum(l2)
        return toList(abs(n1 - n2))

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Subtract two numbers represented as linked lists' executed.")
    l1 = ListNode(1, ListNode(0, ListNode(0)))
    l2 = ListNode(1, ListNode(2))
    result = sol.subtract(l1, l2)
    vals = []
    while result:
        vals.append(result.val); result = result.next
    print(vals)
