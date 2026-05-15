# ============================================================
# Day   : 4
# Ques  : 19
# Topic : Arrays
# Title : Kth - Smallest Element
# Time Complexity  : O(N) average (QuickSelect)
# Space Complexity : O(1)
# ============================================================

import random

class Solution:
    def kthSmallest(self, arr: list[int], k: int) -> int:
        # QuickSelect algorithm
        def partition(lo, hi):
            pivot_idx = random.randint(lo, hi)
            arr[pivot_idx], arr[hi] = arr[hi], arr[pivot_idx]
            pivot = arr[hi]
            store = lo
            for i in range(lo, hi):
                if arr[i] <= pivot:
                    arr[i], arr[store] = arr[store], arr[i]
                    store += 1
            arr[store], arr[hi] = arr[hi], arr[store]
            return store

        lo, hi = 0, len(arr) - 1
        k -= 1
        while lo <= hi:
            p = partition(lo, hi)
            if p == k:
                return arr[p]
            elif p < k:
                lo = p + 1
            else:
                hi = p - 1
        return -1

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Kth - Smallest Element' executed.")
    print(sol.kthSmallest([7, 10, 4, 3, 20, 15], 3))
