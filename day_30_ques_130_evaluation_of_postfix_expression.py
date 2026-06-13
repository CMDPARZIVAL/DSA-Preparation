# ============================================================
# Day   : 30
# Ques  : 130
# Topic : Stacks & Queues
# Title : Evaluation of Postfix Expression
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        # Stack-based evaluation of Reverse Polish Notation
        stack = []
        ops = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: int(a / b),
        }
        for tok in tokens:
            if tok in ops:
                b, a = stack.pop(), stack.pop()
                stack.append(ops[tok](a, b))
            else:
                stack.append(int(tok))
        return stack[0]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Evaluation of Postfix Expression' executed.")
    print(sol.evalRPN(["2","1","+","3","*"]))
