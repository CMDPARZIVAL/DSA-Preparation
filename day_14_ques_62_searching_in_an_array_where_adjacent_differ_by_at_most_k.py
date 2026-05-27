# ============================================================
# Day   : 14
# Ques  : 62
# Topic : Searching & Sorting
# Title : Searching in an array where adjacent differ by at most k
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def search(self, arr: list[int], k: int, target: int) -> int:
        # Jump by max(1, |diff|/k) positions
        i = 0
        while i < len(arr):
            if arr[i] == target:
                return i
            step = max(1, abs(arr[i] - target) // k)
            i += step
        return -1

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Searching in an array where adjacent differ by at most k' executed.")
    print(sol.search([4, 5, 6, 7, 6], 1, 6))
