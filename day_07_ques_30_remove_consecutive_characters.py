# ============================================================
# Day   : 7
# Ques  : 30
# Topic : Strings
# Title : Remove Consecutive Characters
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def removeConsecutive(self, s: str) -> str:
        # Build result keeping only characters different from previous
        result = [s[0]] if s else []
        for ch in s[1:]:
            if ch != result[-1]:
                result.append(ch)
        return "".join(result)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Remove Consecutive Characters' executed.")
    print(sol.removeConsecutive("aabbccddee"))
