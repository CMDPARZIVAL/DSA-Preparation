# ============================================================
# Day   : 6
# Ques  : 28
# Topic : Strings
# Title : Valid Anagram
# Time Complexity  : O(N)
# Space Complexity : O(1) (fixed alphabet)
# ============================================================

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Count frequency using fixed-size array for 26 letters
        if len(s) != len(t):
            return False
        count = [0] * 26
        for a, b in zip(s, t):
            count[ord(a) - ord('a')] += 1
            count[ord(b) - ord('a')] -= 1
        return all(c == 0 for c in count)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Valid Anagram' executed.")
    print(sol.isAnagram("anagram", "nagaram"))
