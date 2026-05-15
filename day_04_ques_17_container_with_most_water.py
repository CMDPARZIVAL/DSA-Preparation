# ============================================================
# Day   : 4
# Ques  : 17
# Topic : Arrays
# Title : Container With Most Water
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxArea(self, height: list[int]) -> int:
        # Two-pointer: always move the shorter side inward
        left, right = 0, len(height) - 1
        max_water = 0
        while left < right:
            max_water = max(max_water, min(height[left], height[right]) * (right - left))
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_water

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Container With Most Water' executed.")
    print(sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))
