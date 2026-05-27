# ============================================================
# Day   : 14
# Ques  : 63
# Topic : Searching & Sorting
# Title : ceiling in a sorted array
# Time Complexity  : O(log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def ceilSearch(self, arr: list[int], target: int) -> int:
        # Binary search for the smallest element >= target
        lo, hi = 0, len(arr) - 1
        result = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if arr[mid] == target:
                return arr[mid]
            elif arr[mid] < target:
                lo = mid + 1
            else:
                result = arr[mid]
                hi = mid - 1
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'ceiling in a sorted array' executed.")
    print(sol.ceilSearch([1, 2, 8, 10, 10, 12, 19], 5))
