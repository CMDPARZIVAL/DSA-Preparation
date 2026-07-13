# ============================================================
# Day   : 53
# Ques  : 232
# Topic : Heaps & Hashing
# Title : Choose k array elements such that difference of maximum and minimum is minimized
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def minDiff(self, arr: list[int], k: int) -> int:
        # Sort; sliding window of size k; answer is min(arr[i+k-1] - arr[i])
        arr.sort()
        n = len(arr)
        if k >= n: return arr[-1] - arr[0]
        min_diff = float("inf")
        for i in range(n - k + 1):
            min_diff = min(min_diff, arr[i + k - 1] - arr[i])
        return min_diff

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Choose k array elements such that difference of maximum and minimum is minimized' executed.")
    print(sol.minDiff([10, 100, 300, 200, 1000, 20, 30], 3))
