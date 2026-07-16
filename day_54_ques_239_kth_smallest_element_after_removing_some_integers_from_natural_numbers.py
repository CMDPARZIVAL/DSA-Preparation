# ============================================================
# Day   : 54
# Ques  : 239
# Topic : Heaps & Hashing
# Title : K-th smallest element after removing some integers from natural numbers
# Time Complexity  : O(N log N + M) where M = K
# Space Complexity : O(N)
# ============================================================

class Solution:
    def kthSmallestAfterRemoval(self, arr: list[int], k: int) -> int:
        # Binary search on answer: count naturals <= x not in removed set
        removed = set(arr)
        removed_sorted = sorted(arr)

        def count_valid(x: int) -> int:
            # Count how many removed elements are <= x
            lo, hi = 0, len(removed_sorted)
            while lo < hi:
                mid = (lo + hi) // 2
                if removed_sorted[mid] <= x:
                    lo = mid + 1
                else:
                    hi = mid
            return x - lo  # x minus removed elements <= x

        lo, hi = 1, k + len(arr)
        while lo < hi:
            mid = (lo + hi) // 2
            if count_valid(mid) >= k:
                hi = mid
            else:
                lo = mid + 1
        return lo

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'K-th smallest element after removing some integers from natural numbers' executed.")
    print(sol.kthSmallestAfterRemoval([2, 3], 4))
