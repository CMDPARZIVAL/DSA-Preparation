# ============================================================
# Day   : 21
# Ques  : 93
# Topic : Backtracking
# Title : Word Break Problem using Backtracking
# Time Complexity  : O(2^N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def wordBreak(self, s: str, wordDict: list[str]) -> list[str]:
        word_set = set(wordDict)
        result = []

        def backtrack(start: int, path: list[str]):
            if start == len(s):
                result.append(" ".join(path)); return
            for end in range(start + 1, len(s) + 1):
                word = s[start:end]
                if word in word_set:
                    path.append(word)
                    backtrack(end, path)
                    path.pop()

        backtrack(0, [])
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Word Break Problem using Backtracking' executed.")
    print(sol.wordBreak("catsanddog", ["cat","cats","and","sand","dog"]))
