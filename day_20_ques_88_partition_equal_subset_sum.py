# ============================================================
# Day   : 20
# Ques  : 88
# Topic : Backtracking
# Title : Partition Equal Subset Sum
# Time Complexity  : O(N * sum)
# Space Complexity : O(sum)
# ============================================================

class Solution:
    def canPartition(self, nums: list[int]) -> bool:
        total = sum(nums)
        if total % 2:
            return False
        target = total // 2
        dp = {0}
        for num in nums:
            dp = {s + num for s in dp} | dp
            if target in dp:
                return True
        return target in dp

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Partition Equal Subset Sum' executed.")
    print(sol.canPartition([1, 5, 11, 5]))
