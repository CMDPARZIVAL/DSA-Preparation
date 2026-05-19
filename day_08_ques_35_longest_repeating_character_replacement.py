# ============================================================
# Day   : 8
# Ques  : 35
# Topic : Strings
# Title : Longest Repeating Character Replacement
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Sliding window: window is valid if (len - max_freq) <= k
        count = {}
        left = max_freq = result = 0
        for right, ch in enumerate(s):
            count[ch] = count.get(ch, 0) + 1
            max_freq = max(max_freq, count[ch])
            while (right - left + 1) - max_freq > k:
                count[s[left]] -= 1
                left += 1
            result = max(result, right - left + 1)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Longest Repeating Character Replacement' executed.")
    print(sol.characterReplacement("AABABBA", 1))
