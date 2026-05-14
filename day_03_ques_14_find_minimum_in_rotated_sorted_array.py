# ============================================================
# Day   : 3
# Ques  : 14
# Topic : Arrays
# Title : Find Minimum in Rotated Sorted Array
# Time Complexity  : O(log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findMin(self, nums: list[int]) -> int:
        # Binary search: if mid > right, minimum is in right half
        left, right = 0, len(nums) - 1
        while left < right:
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid
        return nums[left]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find Minimum in Rotated Sorted Array' executed.")
    print(sol.findMin([3, 4, 5, 1, 2]))
