# ============================================================
# Day   : 8
# Ques  : 37
# Topic : Strings
# Title : Longest Palindromic Substring
# Time Complexity  : O(N^2)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Expand around center for each character
        def expand(l: int, r: int) -> str:
            while l >= 0 and r < len(s) and s[l] == s[r]:
                l -= 1; r += 1
            return s[l + 1:r]
        result = ""
        for i in range(len(s)):
            odd = expand(i, i)
            even = expand(i, i + 1)
            if len(odd) > len(result): result = odd
            if len(even) > len(result): result = even
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Longest Palindromic Substring' executed.")
    print(sol.longestPalindrome("babad"))
