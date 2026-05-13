# ============================================================
# Day   : 2
# Ques  : 7
# Topic : Arrays
# Title : Next Permutation
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        # Find rightmost ascending pair, swap with next greater, reverse suffix
        n = len(nums)
        i = n - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = n - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1:] = nums[i + 1:][::-1]

if __name__ == "__main__":
    sol = Solution()
    nums = [1, 2, 3]
    sol.nextPermutation(nums)
    print(f"Optimal solution for 'Next Permutation' executed.")
    print(nums)
