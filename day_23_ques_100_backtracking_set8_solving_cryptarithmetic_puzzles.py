# ============================================================
# Day   : 23
# Ques  : 100
# Topic : Backtracking
# Title : Backtracking set-8 solving cryptarithmetic puzzles
# Time Complexity  : O(10!)
# Space Complexity : O(N)
# ============================================================

from itertools import permutations

class Solution:
    def solveCryptarithmetic(self, words: list[str], result: str) -> dict[str, int]:
        # Collect unique letters and solve via backtracking / brute force
        unique = list(set("".join(words) + result))
        if len(unique) > 10:
            return {}
        leading = {w[0] for w in words + [result]}
        for perm in permutations(range(10), len(unique)):
            mapping = dict(zip(unique, perm))
            if any(mapping[c] == 0 for c in leading):
                continue
            def word_val(w):
                v = 0
                for ch in w:
                    v = v * 10 + mapping[ch]
                return v
            if sum(word_val(w) for w in words) == word_val(result):
                return mapping
        return {}

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Backtracking set-8 solving cryptarithmetic puzzles' executed.")
    m = sol.solveCryptarithmetic(["SEND", "MORE"], "MONEY")
    print(m)
