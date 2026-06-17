# ============================================================
# Day   : 34
# Ques  : 150
# Topic : Stacks & Queues
# Title : Efficiently implement k-stacks single array
# Time Complexity  : O(1) push/pop
# Space Complexity : O(N)
# ============================================================

class KStacks:
    def __init__(self, k: int, n: int):
        self.k = k; self.n = n
        self.arr = [0] * n
        self.top = [-1] * k
        self.next = list(range(1, n)) + [-1]
        self.free = 0

    def push(self, val: int, sn: int) -> None:
        if self.free == -1: raise Exception("Stack overflow")
        idx = self.free
        self.free = self.next[idx]
        self.next[idx] = self.top[sn]
        self.top[sn] = idx
        self.arr[idx] = val

    def pop(self, sn: int) -> int:
        if self.top[sn] == -1: raise Exception("Stack underflow")
        idx = self.top[sn]
        self.top[sn] = self.next[idx]
        self.next[idx] = self.free
        self.free = idx
        return self.arr[idx]

class Solution:
    pass

if __name__ == "__main__":
    ks = KStacks(3, 10)
    ks.push(15, 2); ks.push(45, 2); ks.push(17, 1); ks.push(49, 1)
    print(f"Optimal solution for 'Efficiently implement k-stacks single array' executed.")
    print(f"Pop from stack 2: {ks.pop(2)}, Pop from stack 1: {ks.pop(1)}")
