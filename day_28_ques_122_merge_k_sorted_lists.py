# ============================================================
# Day   : 28
# Ques  : 122
# Topic : Linked List
# Title : Merge K Sorted Lists
# Time Complexity  : O(N log K)
# Space Complexity : O(K)
# ============================================================

import heapq
from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def mergeKLists(self, lists: list[Optional[ListNode]]) -> Optional[ListNode]:
        # Min-heap of (val, index, node) to always pick smallest
        heap = []
        for i, node in enumerate(lists):
            if node:
                heapq.heappush(heap, (node.val, i, node))
        dummy = ListNode(0)
        curr = dummy
        while heap:
            val, i, node = heapq.heappop(heap)
            curr.next = node; curr = curr.next
            if node.next:
                heapq.heappush(heap, (node.next.val, i, node.next))
        return dummy.next

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Merge K Sorted Lists' executed.")
    l1 = ListNode(1, ListNode(4, ListNode(5)))
    l2 = ListNode(1, ListNode(3, ListNode(4)))
    l3 = ListNode(2, ListNode(6))
    merged = sol.mergeKLists([l1, l2, l3])
    vals = []
    while merged:
        vals.append(merged.val); merged = merged.next
    print(vals)
