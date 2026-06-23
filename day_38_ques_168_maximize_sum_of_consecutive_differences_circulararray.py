# ============================================================
# Day   : 38
# Ques  : 168
# Topic : Greedy
# Title : Maximize sum of consecutive differences circular-array
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxSumDiff(self, arr: list[int]) -> int:
        # Sort; arrange as alternating small-large-small
        arr.sort()
        n = len(arr)
        result = 0
        # Place small values at even positions, large at odd
        for i in range(n // 2):
            result -= 2 * arr[i]
            result += 2 * arr[n - 1 - i]
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Maximize sum of consecutive differences circular-array' executed.")
    print(sol.maxSumDiff([4, 2, 1, 8]))
