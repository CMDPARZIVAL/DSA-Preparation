# ============================================================
# Day   : 9
# Ques  : 42
# Topic : Strings
# Title : Wildcard String Matching
# Time Complexity  : O(N * M)
# Space Complexity : O(N * M)
# ============================================================

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # DP: dp[i][j] = s[:i] matches p[:j]
        m, n = len(s), len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                dp[0][j] = dp[0][j - 1]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == "*":
                    dp[i][j] = dp[i - 1][j] or dp[i][j - 1]
                elif p[j - 1] == "?" or s[i - 1] == p[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
        return dp[m][n]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Wildcard String Matching' executed.")
    print(sol.isMatch("adceb", "*a*b"))
