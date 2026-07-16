# ============================================================
# Day   : 54
# Ques  : 238
# Topic : Heaps & Hashing
# Title : Find the maximum repeating number in O(n) time and O(1) extra space
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxRepeating(self, arr: list[int], k: int) -> int:
        # For each element x, add k to arr[arr[x] % k] to encode frequency
        n = len(arr)
        for i in range(n):
            arr[arr[i] % k] += k
        max_val = max(range(k), key=lambda x: arr[x])
        # Restore array
        for i in range(n):
            arr[i] %= k
        return max_val

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find the maximum repeating number in O(n) time and O(1) extra space' executed.")
    print(sol.maxRepeating([2, 3, 3, 5, 3, 4, 1, 7], 8))
