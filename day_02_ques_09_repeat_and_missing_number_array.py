# ============================================================
# Day   : 2
# Ques  : 9
# Topic : Arrays
# Title : Repeat and Missing Number Array
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findTwoElement(self, arr: list[int]) -> tuple[int, int]:
        # Math approach using sum and sum of squares
        n = len(arr)
        S = n * (n + 1) // 2
        S2 = n * (n + 1) * (2 * n + 1) // 6
        actual_S = sum(arr)
        actual_S2 = sum(x * x for x in arr)
        diff = actual_S - S          # repeating - missing
        diff2 = actual_S2 - S2       # repeating^2 - missing^2
        total = diff2 // diff        # repeating + missing
        repeating = (diff + total) // 2
        missing = total - repeating
        return repeating, missing

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Repeat and Missing Number Array' executed.")
    print(sol.findTwoElement([3, 1, 3]))
