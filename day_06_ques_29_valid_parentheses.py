# ============================================================
# Day   : 6
# Ques  : 29
# Topic : Strings
# Title : Valid parentheses
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def isValid(self, s: str) -> bool:
        # Stack-based matching of opening/closing brackets
        stack = []
        mapping = {")": "(", "}": "{", "]": "["}
        for ch in s:
            if ch in mapping:
                top = stack.pop() if stack else "#"
                if mapping[ch] != top:
                    return False
            else:
                stack.append(ch)
        return not stack

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Valid parentheses' executed.")
    print(sol.isValid("()[]{}"))
