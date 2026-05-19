# ============================================================
# Day   : 8
# Ques  : 38
# Topic : Strings
# Title : Palindromic Substrings
# Time Complexity  : O(N^2)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def countSubstrings(self, s: str) -> int:
        # Expand around center for each position
        count = 0
        def expand(l: int, r: int):
            nonlocal count
            while l >= 0 and r < len(s) and s[l] == s[r]:
                count += 1
                l -= 1; r += 1
        for i in range(len(s)):
            expand(i, i)
            expand(i, i + 1)
        return count

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Palindromic Substrings' executed.")
    print(sol.countSubstrings("aaa"))
