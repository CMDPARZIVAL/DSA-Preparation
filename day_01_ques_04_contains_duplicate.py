# ============================================================
# Day   : 1
# Ques  : 4
# Topic : Arrays
# Title : Contains Duplicate
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        # Use a hash set for O(1) lookups
        seen = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Contains Duplicate' executed.")
    print(sol.containsDuplicate([1, 2, 3, 1]))
