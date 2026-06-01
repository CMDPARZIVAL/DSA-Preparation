# ============================================================
# Day   : 19
# Ques  : 83
# Topic : Backtracking
# Title : Combinational Sum
# Time Complexity  : O(N^(T/M)) where T=target, M=min candidate
# Space Complexity : O(T/M)
# ============================================================

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        candidates.sort()
        result = []

        def backtrack(start: int, combo: list[int], remaining: int):
            if remaining == 0:
                result.append(list(combo)); return
            for i in range(start, len(candidates)):
                if candidates[i] > remaining:
                    break
                combo.append(candidates[i])
                backtrack(i, combo, remaining - candidates[i])
                combo.pop()

        backtrack(0, [], target)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Combinational Sum' executed.")
    print(sol.combinationSum([2, 3, 6, 7], 7))
