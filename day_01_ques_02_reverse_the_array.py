# ============================================================
# Day   : 1
# Ques  : 2
# Topic : Arrays
# Title : Reverse the Array
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def reverseArray(self, arr: list[int]) -> list[int]:
        # Two-pointer in-place reversal
        left, right = 0, len(arr) - 1
        while left < right:
            arr[left], arr[right] = arr[right], arr[left]
            left += 1
            right -= 1
        return arr

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Reverse the Array' executed.")
    print(sol.reverseArray([1, 2, 3, 4, 5]))
