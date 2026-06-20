# ============================================================
# Day   : 36
# Ques  : 159
# Topic : Greedy
# Title : Minimum sum absolute difference pairs two arrays
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def minSumAbsDiff(self, a: list[int], b: list[int]) -> int:
        # Sort both arrays; pair corresponding elements
        a.sort(); b.sort()
        return sum(abs(x - y) for x, y in zip(a, b))

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimum sum absolute difference pairs two arrays' executed.")
    print(sol.minSumAbsDiff([4, 1, 8, 7], [2, 3, 6, 5]))
