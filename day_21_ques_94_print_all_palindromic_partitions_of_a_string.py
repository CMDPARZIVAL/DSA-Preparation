# ============================================================
# Day   : 21
# Ques  : 94
# Topic : Backtracking
# Title : Print all Palindromic Partitions of a String
# Time Complexity  : O(N * 2^N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def palindromicPartition(self, s: str) -> list[list[str]]:
        result = []

        def isPalin(sub: str) -> bool:
            return sub == sub[::-1]

        def backtrack(start: int, path: list[str]):
            if start == len(s):
                result.append(list(path)); return
            for end in range(start + 1, len(s) + 1):
                sub = s[start:end]
                if isPalin(sub):
                    path.append(sub)
                    backtrack(end, path)
                    path.pop()

        backtrack(0, [])
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Print all Palindromic Partitions of a String' executed.")
    print(sol.palindromicPartition("geeks"))
