# ============================================================
# Day   : 3
# Ques  : 12
# Topic : Arrays
# Title : Product of Array Except Self
# Time Complexity  : O(N)
# Space Complexity : O(1) (output array not counted)
# ============================================================

class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # Prefix product then suffix product in one pass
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
    print(f"Optimal solution for 'Product of Array Except Self' executed.")
    print(sol.productExceptSelf([1, 2, 3, 4]))
