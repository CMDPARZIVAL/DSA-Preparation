# ============================================================
# Day   : 32
# Ques  : 137
# Topic : Stacks & Queues
# Title : Design and Implement Special stack
# Time Complexity  : O(1)
# Space Complexity : O(N)
# ============================================================

class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        min_val = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(min_val)

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]

class Solution:
    pass

if __name__ == "__main__":
    ms = MinStack()
    ms.push(-2); ms.push(0); ms.push(-3)
    print(f"Optimal solution for 'Design and Implement Special stack' executed.")
    print(f"Min: {ms.getMin()}, Top: {ms.top()}")
