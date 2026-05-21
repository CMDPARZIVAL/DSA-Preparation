# ============================================================
# Day   : 10
# Ques  : 46
# Topic : Strings
# Title : Minimum Window Substring
# Time Complexity  : O(N + M)
# Space Complexity : O(N + M)
# ============================================================

from collections import Counter

class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Classic sliding window with two frequency maps
        if not t or not s:
            return ""
        need = Counter(t)
        missing = len(t)
        best_l = best_r = 0
        best_len = float('inf')
        left = 0
        for right, ch in enumerate(s):
            if need[ch] > 0:
                missing -= 1
            need[ch] -= 1
            if missing == 0:
                while need[s[left]] < 0:
                    need[s[left]] += 1
                    left += 1
                if right - left + 1 < best_len:
                    best_len = right - left + 1
                    best_l, best_r = left, right
                need[s[left]] += 1
                missing += 1
                left += 1
        return s[best_l:best_r + 1] if best_len < float('inf') else ""

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimum Window Substring' executed.")
    print(sol.minWindow("ADOBECODEBANC", "ABC"))
