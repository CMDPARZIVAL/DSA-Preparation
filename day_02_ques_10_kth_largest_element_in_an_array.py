# ============================================================
# Day   : 2
# Ques  : 10
# Topic : Arrays
# Title : Kth-Largest Element in an Array
# Time Complexity  : O(N log K)
# Space Complexity : O(K)
# ============================================================

import heapq

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        # Min-heap of size k; top is the kth largest
        return heapq.nlargest(k, nums)[-1]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Kth-Largest Element in an Array' executed.")
    print(sol.findKthLargest([3, 2, 1, 5, 6, 4], 2))
