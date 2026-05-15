# ============================================================
# Day   : 4
# Ques  : 16
# Topic : Arrays
# Title : 3Sum
# Time Complexity  : O(N^2)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        # Sort then use two pointers for each fixed element
        nums.sort()
        result = []
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    result.append([nums[i], nums[left], nums[right]])
                    while left < right and nums[left] == nums[left + 1]:
                        left += 1
                    while left < right and nums[right] == nums[right - 1]:
                        right -= 1
                    left += 1; right -= 1
                elif total < 0:
                    left += 1
                else:
                    right -= 1
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for '3Sum' executed.")
    print(sol.threeSum([-1, 0, 1, 2, -1, -4]))
