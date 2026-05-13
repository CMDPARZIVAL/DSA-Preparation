# ============================================================
# Day   : 2
# Ques  : 6
# Topic : Arrays
# Title : Search in Rotated Sorted Array
# Time Complexity  : O(log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def search(self, nums: list[int], target: int) -> int:
        # Modified binary search on rotated array
        left, right = 0, len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[left] <= nums[mid]:
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Search in Rotated Sorted Array' executed.")
    print(sol.search([4, 5, 6, 7, 0, 1, 2], 0))
