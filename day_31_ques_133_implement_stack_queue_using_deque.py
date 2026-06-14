# ============================================================
# Day   : 31
# Ques  : 133
# Topic : Stacks & Queues
# Title : Implement Stack Queue using Deque
# Time Complexity  : O(1)
# Space Complexity : O(N)
# ============================================================

from collections import deque

class StackUsingDeque:
    def __init__(self): self.dq = deque()
    def push(self, x): self.dq.append(x)
    def pop(self): return self.dq.pop()
    def top(self): return self.dq[-1]

class QueueUsingDeque:
    def __init__(self): self.dq = deque()
    def enqueue(self, x): self.dq.append(x)
    def dequeue(self): return self.dq.popleft()
    def front(self): return self.dq[0]

class Solution:
    pass

if __name__ == "__main__":
    s = StackUsingDeque()
    s.push(1); s.push(2); print(f"Stack pop: {s.pop()}")
    q = QueueUsingDeque()
    q.enqueue(1); q.enqueue(2); print(f"Queue dequeue: {q.dequeue()}")
    print(f"Optimal solution for 'Implement Stack Queue using Deque' executed.")
