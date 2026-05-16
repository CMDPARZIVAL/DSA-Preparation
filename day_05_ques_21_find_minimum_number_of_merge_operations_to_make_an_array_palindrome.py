# ============================================================
# Day   : 5
# Ques  : 21
# Topic : Arrays
# Title : Find Minimum Number of Merge Operations to Make an Array Palindrome
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def minMergeOps(self, arr: list[int]) -> int:
        # Two pointers; merge smaller side until equal, count merges
        left, right = 0, len(arr) - 1
        ops = 0
        while left < right:
            if arr[left] == arr[right]:
                left += 1; right -= 1
            elif arr[left] < arr[right]:
                arr[left + 1] += arr[left]
                left += 1
                ops += 1
            else:
                arr[right - 1] += arr[right]
                right -= 1
                ops += 1
        return ops

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find Minimum Number of Merge Operations to Make an Array Palindrome' executed.")
    print(sol.minMergeOps([1, 4, 5, 1]))
