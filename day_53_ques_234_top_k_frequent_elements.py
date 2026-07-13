# ============================================================
# Day   : 53
# Ques  : 234
# Topic : Heaps & Hashing
# Title : Top K Frequent Elements
# Time Complexity  : O(N log K)
# Space Complexity : O(N)
# ============================================================

import heapq
from collections import Counter

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # Count frequencies then use min-heap of size k
        freq = Counter(nums)
        return heapq.nlargest(k, freq.keys(), key=freq.get)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Top K Frequent Elements' executed.")
    print(sol.topKFrequent([1,1,1,2,2,3], 2))
