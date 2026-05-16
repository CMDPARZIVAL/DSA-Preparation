# ============================================================
# Day   : 5
# Ques  : 22
# Topic : Arrays
# Title : Given an Array of Numbers Arrange the Numbers to Form the Biggest Number
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

from functools import cmp_to_key

class Solution:
    def largestNumber(self, nums: list[int]) -> str:
        # Custom comparator: prefer arrangement with larger concatenation
        def compare(a, b):
            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            return 0
        strs = [str(n) for n in nums]
        strs.sort(key=cmp_to_key(compare))
        result = "".join(strs)
        return "0" if result[0] == "0" else result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Given an Array of Numbers Arrange the Numbers to Form the Biggest Number' executed.")
    print(sol.largestNumber([3, 30, 34, 5, 9]))
