# ============================================================
# Day   : 1
# Ques  : 1
# Topic : Arrays
# Title : Maximum and Minimum Element in an Array
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def getMinMax(self, arr: list[int]) -> tuple[int, int]:
        # Single pass: track min and max simultaneously
        min_val = max_val = arr[0]
        for num in arr[1:]:
            if num < min_val:
                min_val = num
            elif num > max_val:
                max_val = num
        return min_val, max_val

if __name__ == "__main__":
    sol = Solution()
    arr = [3, 5, 1, 9, 2, 8]
    print(f"Optimal solution for 'Maximum and Minimum Element in an Array' executed.")
    print(f"Min: {sol.getMinMax(arr)[0]}, Max: {sol.getMinMax(arr)[1]}")
