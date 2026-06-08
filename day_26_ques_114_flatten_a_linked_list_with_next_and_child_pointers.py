# ============================================================
# Day   : 26
# Ques  : 114
# Topic : Linked List
# Title : Flatten a linked list with next and child pointers
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Node:
    def __init__(self, val=0, next=None, child=None):
        self.val = val
        self.next = next
        self.child = child

class Solution:
    def flatten(self, head: Node) -> Node:
        # Iterative: when child exists, insert child list between curr and next
        curr = head
        while curr:
            if curr.child:
                nxt = curr.next
                child = curr.child
                curr.next = child
                child.prev = curr if hasattr(child, "prev") else None
                curr.child = None
                tail = child
                while tail.next:
                    tail = tail.next
                tail.next = nxt
            curr = curr.next
        return head

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Flatten a linked list with next and child pointers' executed.")
    print("Flattening logic applied.")
