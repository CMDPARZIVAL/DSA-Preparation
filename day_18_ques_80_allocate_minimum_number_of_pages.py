# ============================================================
# Day   : 18
# Ques  : 80
# Topic : Searching & Sorting
# Title : Allocate Minimum number of Pages
# Time Complexity  : O(N log(sum))
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findPages(self, arr: list[int], k: int) -> int:
        # Binary search on answer (max pages per student)
        if k > len(arr):
            return -1

        def canAllocate(max_pages: int) -> bool:
            students = 1
            pages = 0
            for p in arr:
                if p > max_pages:
                    return False
                if pages + p > max_pages:
                    students += 1
                    pages = p
                else:
                    pages += p
            return students <= k

        lo, hi = max(arr), sum(arr)
        ans = hi
        while lo <= hi:
            mid = (lo + hi) // 2
            if canAllocate(mid):
                ans = mid
                hi = mid - 1
            else:
                lo = mid + 1
        return ans

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Allocate Minimum number of Pages' executed.")
    print(sol.findPages([12, 34, 67, 90], 2))
