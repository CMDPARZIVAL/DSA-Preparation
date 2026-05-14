# ============================================================
# Day   : 3
# Ques  : 13
# Topic : Arrays
# Title : Maximum Product Subarray
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        # Track current max and min (negatives can flip)
        max_prod = min_prod = result = nums[0]
        for num in nums[1:]:
            candidates = (num, max_prod * num, min_prod * num)
            max_prod = max(candidates)
            min_prod = min(candidates)
            result = max(result, max_prod)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Maximum Product Subarray' executed.")
    print(sol.maxProduct([2, 3, -2, 4]))
