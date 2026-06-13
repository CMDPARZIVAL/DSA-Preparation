# ============================================================
# Day   : 30
# Ques  : 131
# Topic : Stacks & Queues
# Title : Implement Stack using Queues
# Time Complexity  : O(N) push, O(1) pop/top
# Space Complexity : O(N)
# ============================================================

from collections import deque

class MyStack:
    def __init__(self):
        self.q = deque()

    def push(self, x: int) -> None:
        self.q.append(x)
        for _ in range(len(self.q) - 1):
            self.q.append(self.q.popleft())

    def pop(self) -> int:
        return self.q.popleft()

    def top(self) -> int:
        return self.q[0]

    def empty(self) -> bool:
        return not self.q

class Solution:
    pass

if __name__ == "__main__":
    s = MyStack()
    s.push(1); s.push(2)
    print(f"Optimal solution for 'Implement Stack using Queues' executed.")
    print(f"Top: {s.top()}, Pop: {s.pop()}")
