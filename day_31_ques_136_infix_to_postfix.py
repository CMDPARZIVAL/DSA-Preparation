# ============================================================
# Day   : 31
# Ques  : 136
# Topic : Stacks & Queues
# Title : Infix to Postfix
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def infixToPostfix(self, expr: str) -> str:
        # Shunting-yard algorithm
        precedence = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
        stack, result = [], []
        for ch in expr:
            if ch.isalnum():
                result.append(ch)
            elif ch == "(":
                stack.append(ch)
            elif ch == ")":
                while stack and stack[-1] != "(":
                    result.append(stack.pop())
                stack.pop()
            else:
                while (stack and stack[-1] != "(" and
                       precedence.get(stack[-1], 0) >= precedence.get(ch, 0)):
                    result.append(stack.pop())
                stack.append(ch)
        while stack:
            result.append(stack.pop())
        return "".join(result)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Infix to Postfix' executed.")
    print(sol.infixToPostfix("a+b*(c^d-e)^(f+g*h)-i"))
