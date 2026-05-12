# ============================================================
# Day   : 1
# Ques  : 3
# Topic : Arrays
# Title : Maximum-Subarray
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        # Kadane's Algorithm
        max_sum = current_sum = nums[0]
        for num in nums[1:]:
            current_sum = max(num, current_sum + num)
            max_sum = max(max_sum, current_sum)
        return max_sum

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Maximum-Subarray' executed.")
    print(sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
