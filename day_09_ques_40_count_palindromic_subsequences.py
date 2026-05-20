# ============================================================
# Day   : 9
# Ques  : 40
# Topic : Strings
# Title : Count Palindromic Subsequences
# Time Complexity  : O(N^2)
# Space Complexity : O(N^2)
# ============================================================

class Solution:
    def countPalindromicSubsequences(self, s: str) -> int:
        # DP: dp[i][j] = count of palindromic subsequences in s[i..j]
        n = len(s)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                if s[i] == s[j]:
                    dp[i][j] = dp[i + 1][j] + dp[i][j - 1] + 1
                else:
                    dp[i][j] = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1]
        return dp[0][n - 1]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Count Palindromic Subsequences' executed.")
    print(sol.countPalindromicSubsequences("abcb"))
