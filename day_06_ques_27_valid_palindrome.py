# ============================================================
# Day   : 6
# Ques  : 27
# Topic : Strings
# Title : Valid Palindrome
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Two pointers, skip non-alphanumeric
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1; right -= 1
        return True

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Valid Palindrome' executed.")
    print(sol.isPalindrome("A man, a plan, a canal: Panama"))
