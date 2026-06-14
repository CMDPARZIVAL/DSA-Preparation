# ============================================================
# Day   : 31
# Ques  : 132
# Topic : Stacks & Queues
# Title : Queue Reversal
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

from collections import deque

class Solution:
    def reverseQueue(self, q: deque) -> deque:
        # Use a stack to reverse the queue
        stack = []
        while q:
            stack.append(q.popleft())
        while stack:
            q.append(stack.pop())
        return q

if __name__ == "__main__":
    sol = Solution()
    q = deque([1, 2, 3, 4, 5])
    print(f"Optimal solution for 'Queue Reversal' executed.")
    print(list(sol.reverseQueue(q)))
