# ============================================================
# Day   : 15
# Ques  : 65
# Topic : Searching & Sorting
# Title : majority element
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        # Boyer-Moore Voting Algorithm
        candidate, count = None, 0
        for num in nums:
            if count == 0:
                candidate = num
            count += 1 if num == candidate else -1
        return candidate

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'majority element' executed.")
    print(sol.majorityElement([3, 2, 3]))
