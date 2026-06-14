# ============================================================
# Day   : 31
# Ques  : 135
# Topic : Stacks & Queues
# Title : Design Stack with Middle Operation
# Time Complexity  : O(1) all operations
# Space Complexity : O(N)
# ============================================================

class DLNode:
    def __init__(self, val):
        self.val = val
        self.prev = self.next = None

class MiddleStack:
    def __init__(self):
        self.head = self.mid = None
        self.size = 0

    def push(self, x: int) -> None:
        node = DLNode(x)
        node.next = self.head
        if self.head:
            self.head.prev = node
        self.head = node
        self.size += 1
        if self.size == 1:
            self.mid = node
        elif self.size % 2 == 0:
            self.mid = self.mid.prev

    def pop(self) -> int:
        if not self.head: return -1
        val = self.head.val
        self.head = self.head.next
        if self.head: self.head.prev = None
        self.size -= 1
        if self.size % 2 == 1 and self.mid:
            self.mid = self.mid.next
        return val

    def getMiddle(self) -> int:
        return self.mid.val if self.mid else -1

    def deleteMiddle(self) -> int:
        if not self.mid: return -1
        val = self.mid.val
        prev_node = self.mid.prev
        next_node = self.mid.next
        if prev_node: prev_node.next = next_node
        if next_node: next_node.prev = prev_node
        if self.size % 2 == 0:
            self.mid = next_node
        else:
            self.mid = prev_node
        self.size -= 1
        return val

class Solution:
    pass

if __name__ == "__main__":
    ms = MiddleStack()
    for v in [1, 2, 3, 4, 5]:
        ms.push(v)
    print(f"Optimal solution for 'Design Stack with Middle Operation' executed.")
    print(f"Middle: {ms.getMiddle()}")
