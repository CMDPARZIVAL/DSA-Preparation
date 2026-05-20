# ============================================================
# Day   : 9
# Ques  : 41
# Topic : Strings
# Title : Smallest Window in a String Containing all the Characters of Another String
# Time Complexity  : O(N)
# Space Complexity : O(K) where K = unique chars in pattern
# ============================================================

from collections import Counter

class Solution:
    def smallestWindow(self, s: str, p: str) -> str:
        # Sliding window with character frequency tracking
        need = Counter(p)
        missing = len(p)
        best = ""
        left = 0
        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            if missing == 0:
                while need[s[left]] < 0:
                    need[s[left]] += 1
                    left += 1
                window = s[left:right + 1]
                if not best or len(window) < len(best):
                    best = window
                need[s[left]] += 1
                missing += 1
                left += 1
        return best

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Smallest Window in a String Containing all the Characters of Another String' executed.")
    print(sol.smallestWindow("timetopractice", "toc"))
