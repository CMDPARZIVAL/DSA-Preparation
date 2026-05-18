# ============================================================
# Day   : 7
# Ques  : 31
# Topic : Strings
# Title : Longest Common Prefix
# Time Complexity  : O(S) where S = total characters
# Space Complexity : O(1)
# ============================================================

class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        # Sort and compare only first and last strings
        if not strs:
            return ""
        strs.sort()
        prefix = ""
        for a, b in zip(strs[0], strs[-1]):
            if a == b:
                prefix += a
            else:
                break
        return prefix

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Longest Common Prefix' executed.")
    print(sol.longestCommonPrefix(["flower", "flow", "flight"]))
