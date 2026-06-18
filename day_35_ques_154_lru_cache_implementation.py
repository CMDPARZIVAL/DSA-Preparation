# ============================================================
# Day   : 35
# Ques  : 154
# Topic : Stacks & Queues
# Title : lru cache implementation
# Time Complexity  : O(1) get and put
# Space Complexity : O(capacity)
# ============================================================

from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity: int):
        self.cap = capacity
        self.cache = OrderedDict()

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.cap:
            self.cache.popitem(last=False)

class Solution:
    pass

if __name__ == "__main__":
    lru = LRUCache(2)
    lru.put(1, 1); lru.put(2, 2)
    print(f"Optimal solution for 'lru cache implementation' executed.")
    print(lru.get(1)); lru.put(3, 3); print(lru.get(2))
