# ============================================================
# Day   : 31
# Ques  : 134
# Topic : Stacks & Queues
# Title : Reverse first k elements of queue
# Time Complexity  : O(N)
# Space Complexity : O(K)
# ============================================================

from collections import deque

class Solution:
    def reverseFirstK(self, q: deque, k: int) -> deque:
        # Push first k to stack, pop back to queue, rotate rest
        stack = []
        for _ in range(k):
            stack.append(q.popleft())
        while stack:
            q.appendleft(stack.pop())
        for _ in range(len(q) - k):
            q.append(q.popleft())
        return q

if __name__ == "__main__":
    sol = Solution()
    q = deque([1, 2, 3, 4, 5])
    print(f"Optimal solution for 'Reverse first k elements of queue' executed.")
    print(list(sol.reverseFirstK(q, 3)))
