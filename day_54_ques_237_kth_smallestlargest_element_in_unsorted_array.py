# ============================================================
# Day   : 54
# Ques  : 237
# Topic : Heaps & Hashing
# Title : K'th Smallest/Largest Element in Unsorted Array
# Time Complexity  : O(N) average via QuickSelect
# Space Complexity : O(1)
# ============================================================

import random

class Solution:
    def kthSmallest(self, arr: list[int], k: int) -> int:
        def quickSelect(lo, hi, k):
            pivot_idx = random.randint(lo, hi)
            arr[pivot_idx], arr[hi] = arr[hi], arr[pivot_idx]
            pivot = arr[hi]
            store = lo
            for i in range(lo, hi):
                if arr[i] <= pivot:
                    arr[i], arr[store] = arr[store], arr[i]
                    store += 1
            arr[store], arr[hi] = arr[hi], arr[store]
            if store == k - 1: return arr[store]
            elif store < k - 1: return quickSelect(store + 1, hi, k)
            else: return quickSelect(lo, store - 1, k)
        return quickSelect(0, len(arr) - 1, k)

    def kthLargest(self, arr: list[int], k: int) -> int:
        return self.kthSmallest(arr, len(arr) - k + 1)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'K'th Smallest/Largest Element in Unsorted Array' executed.")
    print(f"3rd Smallest: {sol.kthSmallest([7,10,4,3,20,15], 3)}")
    print(f"3rd Largest: {sol.kthLargest([7,10,4,3,20,15], 3)}")
