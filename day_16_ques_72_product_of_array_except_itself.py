# ============================================================
# Day   : 16
# Ques  : 72
# Topic : Searching & Sorting
# Title : Product of Array except itself
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # Prefix pass then suffix pass
        n = len(nums)
        result = [1] * n
        prefix = 1
        for i in range(n):
            result[i] = prefix
            prefix *= nums[i]
        suffix = 1
        for i in range(n - 1, -1, -1):
            result[i] *= suffix
            suffix *= nums[i]
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Product of Array except itself' executed.")
    print(sol.productExceptSelf([1, 2, 3, 4]))
