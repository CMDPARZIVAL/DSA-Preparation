# ============================================================
# Day   : 36
# Ques  : 158
# Topic : Greedy
# Title : Minimum sum two numbers formed digits array-2
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def minSum(self, arr: list[int]) -> int:
        # Sort digits; alternate between two numbers to minimize sum
        arr.sort()
        n1, n2 = 0, 0
        for i, d in enumerate(arr):
            if i % 2 == 0:
                n1 = n1 * 10 + d
            else:
                n2 = n2 * 10 + d
        return n1 + n2

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimum sum two numbers formed digits array-2' executed.")
    print(sol.minSum([6, 8, 4, 5, 2, 3]))
