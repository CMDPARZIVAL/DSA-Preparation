# ============================================================
# Day   : 17
# Ques  : 75
# Topic : Searching & Sorting
# Title : Find Four Elements that Sum to a Given Value
# Time Complexity  : O(N^3)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        # Sort + two outer loops + two-pointer inner search
        nums.sort()
        n = len(nums)
        result = []
        for i in range(n - 3):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            for j in range(i + 1, n - 2):
                if j > i + 1 and nums[j] == nums[j - 1]:
                    continue
                left, right = j + 1, n - 1
                while left < right:
                    total = nums[i] + nums[j] + nums[left] + nums[right]
                    if total == target:
                        result.append([nums[i], nums[j], nums[left], nums[right]])
                        while left < right and nums[left] == nums[left + 1]: left += 1
                        while left < right and nums[right] == nums[right - 1]: right -= 1
                        left += 1; right -= 1
                    elif total < target:
                        left += 1
                    else:
                        right -= 1
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find Four Elements that Sum to a Given Value' executed.")
    print(sol.fourSum([1, 0, -1, 0, -2, 2], 0))
