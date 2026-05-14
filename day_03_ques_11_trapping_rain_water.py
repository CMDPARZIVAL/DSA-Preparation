# ============================================================
# Day   : 3
# Ques  : 11
# Topic : Arrays
# Title : Trapping Rain Water
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def trap(self, height: list[int]) -> int:
        # Two-pointer approach
        left, right = 0, len(height) - 1
        left_max = right_max = water = 0
        while left < right:
            if height[left] < height[right]:
                if height[left] >= left_max:
                    left_max = height[left]
                else:
                    water += left_max - height[left]
                left += 1
            else:
                if height[right] >= right_max:
                    right_max = height[right]
                else:
                    water += right_max - height[right]
                right -= 1
        return water

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Trapping Rain Water' executed.")
    print(sol.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]))
