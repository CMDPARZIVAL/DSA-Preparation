# ============================================================
# Day   : 11
# Ques  : 48
# Topic : Strings
# Title : Word Wrap
# Time Complexity  : O(N^2)
# Space Complexity : O(N^2)
# ============================================================

class Solution:
    def wordWrap(self, words: list[int], k: int) -> int:
        # DP to minimize total extra spaces cost
        n = len(words)
        extras = [[0] * n for _ in range(n)]
        for i in range(n):
            extras[i][i] = k - words[i]
            for j in range(i + 1, n):
                extras[i][j] = extras[i][j - 1] - words[j] - 1
        cost = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                if extras[i][j] < 0:
                    cost[i][j] = float('inf')
                elif j == n - 1 and extras[i][j] >= 0:
                    cost[i][j] = 0
                else:
                    cost[i][j] = extras[i][j] ** 2
        dp = [float('inf')] * n
        p = [0] * n
        for j in range(n):
            for i in range(j + 1):
                c = cost[i][j] + (dp[i - 1] if i > 0 else 0)
                if c < dp[j]:
                    dp[j] = c
                    p[j] = i
        return dp[n - 1]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Word Wrap' executed.")
    print(sol.wordWrap([3, 2, 2, 5], 6))
