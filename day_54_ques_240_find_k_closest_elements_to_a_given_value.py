# ============================================================
# Day   : 54
# Ques  : 240
# Topic : Heaps & Hashing
# Title : Find k closest elements to a given value
# Time Complexity  : O(log N + K)
# Space Complexity : O(K)
# ============================================================

import bisect

class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        # Binary search for insertion point, then two-pointer expansion
        lo = 0
        hi = len(arr) - k
        while lo < hi:
            mid = (lo + hi) // 2
            if x - arr[mid] > arr[mid + k] - x:
                lo = mid + 1
            else:
                hi = mid
        return arr[lo:lo + k]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find k closest elements to a given value' executed.")
    print(sol.findClosestElements([1, 2, 3, 4, 5], 4, 3))
