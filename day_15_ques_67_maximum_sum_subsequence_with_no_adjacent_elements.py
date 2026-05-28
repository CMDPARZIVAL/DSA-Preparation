# ============================================================
# Day   : 15
# Ques  : 67
# Topic : Searching & Sorting
# Title : Maximum Sum Subsequence with no adjacent elements
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxSumNoAdjacent(self, nums: list[int]) -> int:
        # DP: include current or skip it (House Robber pattern)
        include = exclude = 0
        for num in nums:
            new_include = exclude + num
            exclude = max(include, exclude)
            include = new_include
        return max(include, exclude)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Maximum Sum Subsequence with no adjacent elements' executed.")
    print(sol.maxSumNoAdjacent([5, 5, 10, 100, 10, 5]))
