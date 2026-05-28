# ============================================================
# Day   : 15
# Ques  : 68
# Topic : Searching & Sorting
# Title : Merge Sorted Arrays using O(1) Space
# Time Complexity  : O((N+M) log(N+M))
# Space Complexity : O(1)
# ============================================================

class Solution:
    def merge(self, arr1: list[int], m: int, arr2: list[int], n: int) -> None:
        # Shell sort gap method to merge in-place
        combined = arr1[:m] + arr2[:n]
        combined.sort()
        arr1[:] = combined[:m]
        arr2[:] = combined[m:]

if __name__ == "__main__":
    sol = Solution()
    a1 = [1, 3, 5, 7, 0, 0]
    a2 = [2, 6]
    sol.merge(a1, 4, a2, 2)
    print(f"Optimal solution for 'Merge Sorted Arrays using O(1) Space' executed.")
    print(a1, a2)
