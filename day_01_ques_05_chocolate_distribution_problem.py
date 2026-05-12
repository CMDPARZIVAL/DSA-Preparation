# ============================================================
# Day   : 1
# Ques  : 5
# Topic : Arrays
# Title : Chocolate Distribution Problem
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findMinDiff(self, arr: list[int], m: int) -> int:
        # Sort then find minimum difference between any window of size m
        arr.sort()
        n = len(arr)
        min_diff = float('inf')
        for i in range(n - m + 1):
            min_diff = min(min_diff, arr[i + m - 1] - arr[i])
        return min_diff

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Chocolate Distribution Problem' executed.")
    print(sol.findMinDiff([7, 3, 2, 4, 9, 12, 56], 3))
