# ============================================================
# Day   : 17
# Ques  : 77
# Topic : Searching & Sorting
# Title : Median of Stream of Integers Running Integers
# Time Complexity  : O(log N) per insertion, O(1) per query
# Space Complexity : O(N)
# ============================================================

import heapq

class MedianFinder:
    def __init__(self):
        # max-heap for lower half (negate), min-heap for upper half
        self.lower = []
        self.upper = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.lower, -num)
        heapq.heappush(self.upper, -heapq.heappop(self.lower))
        if len(self.upper) > len(self.lower):
            heapq.heappush(self.lower, -heapq.heappop(self.upper))

    def findMedian(self) -> float:
        if len(self.lower) > len(self.upper):
            return float(-self.lower[0])
        return (-self.lower[0] + self.upper[0]) / 2.0

class Solution:
    def solve(self) -> None:
        pass

if __name__ == "__main__":
    mf = MedianFinder()
    for num in [5, 15, 1, 3]:
        mf.addNum(num)
        print(f"Median after adding {num}: {mf.findMedian()}")
    print(f"Optimal solution for 'Median of Stream of Integers Running Integers' executed.")
