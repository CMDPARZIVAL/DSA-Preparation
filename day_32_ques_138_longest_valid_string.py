# ============================================================
# Day   : 32
# Ques  : 138
# Topic : Stacks & Queues
# Title : Longest Valid String
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def longestValidParentheses(self, s: str) -> int:
        # Stack stores indices; base index for valid substring calculation
        stack = [-1]
        max_len = 0
        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    max_len = max(max_len, i - stack[-1])
        return max_len

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Longest Valid String' executed.")
    print(sol.longestValidParentheses(")()())"))
