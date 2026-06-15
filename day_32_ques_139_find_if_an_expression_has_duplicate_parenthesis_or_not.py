# ============================================================
# Day   : 32
# Ques  : 139
# Topic : Stacks & Queues
# Title : Find if an expression has duplicate parenthesis or not
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def hasDuplicateParenthesis(self, expr: str) -> bool:
        # Stack: when we see ')', count elements between matching '('
        stack = []
        for ch in expr:
            if ch != ")":
                stack.append(ch)
            else:
                count = 0
                while stack and stack[-1] != "(":
                    stack.pop(); count += 1
                stack.pop()  # pop "("
                if count == 0:
                    return True
        return False

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find if an expression has duplicate parenthesis or not' executed.")
    print(sol.hasDuplicateParenthesis("((a+b))"))
