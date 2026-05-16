# ============================================================
# Day   : 5
# Ques  : 25
# Topic : Arrays
# Title : Print all Possible Combinations of r Elements in a Given Array of Size n
# Time Complexity  : O(C(n,r) * r)
# Space Complexity : O(r)
# ============================================================

class Solution:
    def combinationUtil(self, arr: list[int], r: int) -> list[list[int]]:
        # Recursive backtracking to generate all C(n, r) combinations
        result = []
        def backtrack(start: int, combo: list[int]):
            if len(combo) == r:
                result.append(list(combo))
                return
            for i in range(start, len(arr)):
                combo.append(arr[i])
                backtrack(i + 1, combo)
                combo.pop()
        backtrack(0, [])
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Print all Possible Combinations of r Elements in a Given Array of Size n' executed.")
    print(sol.combinationUtil([1, 2, 3, 4, 5], 3))
