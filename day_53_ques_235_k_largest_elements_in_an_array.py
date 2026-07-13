# ============================================================
# Day   : 53
# Ques  : 235
# Topic : Heaps & Hashing
# Title : k largest elements in an array
# Time Complexity  : O(N log K)
# Space Complexity : O(K)
# ============================================================

import heapq

class Solution:
    def kLargest(self, arr: list[int], k: int) -> list[int]:
        # Min-heap of size k; maintain only k largest elements
        heap = arr[:k]
        heapq.heapify(heap)
        for num in arr[k:]:
            if num > heap[0]:
                heapq.heapreplace(heap, num)
        return sorted(heap, reverse=True)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'k largest elements in an array' executed.")
    print(sol.kLargest([1, 23, 12, 9, 30, 2, 50], 3))
