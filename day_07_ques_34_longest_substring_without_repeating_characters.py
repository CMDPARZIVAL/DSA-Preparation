# ============================================================
# Day   : 7
# Ques  : 34
# Topic : Strings
# Title : Longest Substring without Repeating Characters
# Time Complexity  : O(N)
# Space Complexity : O(min(N, M)) where M=charset size
# ============================================================

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Sliding window with last-seen index map
        last_seen = {}
        left = max_len = 0
        for right, ch in enumerate(s):
            if ch in last_seen and last_seen[ch] >= left:
                left = last_seen[ch] + 1
            last_seen[ch] = right
            max_len = max(max_len, right - left + 1)
        return max_len

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Longest Substring without Repeating Characters' executed.")
    print(sol.lengthOfLongestSubstring("abcabcbb"))
