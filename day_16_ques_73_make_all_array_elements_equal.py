# ============================================================
# Day   : 16
# Ques  : 73
# Topic : Searching & Sorting
# Title : Make all Array Elements Equal
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def minCostToEqual(self, nums: list[int]) -> int:
        # Optimal target is the median; cost = sum of abs differences
        nums.sort()
        median = nums[len(nums) // 2]
        return sum(abs(x - median) for x in nums)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Make all Array Elements Equal' executed.")
    print(sol.minCostToEqual([1, 2, 3]))
