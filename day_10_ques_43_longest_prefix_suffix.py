# ============================================================
# Day   : 10
# Ques  : 43
# Topic : Strings
# Title : Longest Prefix Suffix
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def lps(self, s: str) -> int:
        # KMP failure function: longest proper prefix that is also suffix
        n = len(s)
        fail = [0] * n
        j = 0
        for i in range(1, n):
            while j > 0 and s[i] != s[j]:
                j = fail[j - 1]
            if s[i] == s[j]:
                j += 1
            fail[i] = j
        return fail[-1]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Longest Prefix Suffix' executed.")
    print(sol.lps("abacabab"))
