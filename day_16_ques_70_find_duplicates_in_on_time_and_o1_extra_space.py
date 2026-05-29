# ============================================================
# Day   : 16
# Ques  : 70
# Topic : Searching & Sorting
# Title : Find Duplicates in O(n) Time and O(1) Extra Space
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        # Use index as hash; negate visited elements to mark them
        result = []
        for num in nums:
            idx = abs(num) - 1
            if nums[idx] < 0:
                result.append(abs(num))
            else:
                nums[idx] *= -1
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find Duplicates in O(n) Time and O(1) Extra Space' executed.")
    print(sol.findDuplicates([4, 3, 2, 7, 8, 2, 3, 1]))
