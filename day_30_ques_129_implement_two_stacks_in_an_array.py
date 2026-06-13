# ============================================================
# Day   : 30
# Ques  : 129
# Topic : Stacks & Queues
# Title : Implement two stacks in an Array
# Time Complexity  : O(1) per push/pop
# Space Complexity : O(N)
# ============================================================

class TwoStacks:
    def __init__(self, n: int):
        self.arr = [None] * n
        self.top1 = -1
        self.top2 = n

    def push1(self, val: int) -> None:
        if self.top1 < self.top2 - 1:
            self.top1 += 1
            self.arr[self.top1] = val

    def push2(self, val: int) -> None:
        if self.top1 < self.top2 - 1:
            self.top2 -= 1
            self.arr[self.top2] = val

    def pop1(self) -> int:
        if self.top1 >= 0:
            val = self.arr[self.top1]
            self.top1 -= 1
            return val
        return -1

    def pop2(self) -> int:
        if self.top2 < len(self.arr):
            val = self.arr[self.top2]
            self.top2 += 1
            return val
        return -1

class Solution:
    pass

if __name__ == "__main__":
    ts = TwoStacks(10)
    ts.push1(5); ts.push2(10); ts.push1(15); ts.push2(20)
    print(f"Optimal solution for 'Implement two stacks in an Array' executed.")
    print(f"Pop1: {ts.pop1()}, Pop2: {ts.pop2()}")
