# ============================================================
# Day   : 33
# Ques  : 142
# Topic : Stacks & Queues
# Title : Sort a stack using Recursion
# Time Complexity  : O(N^2)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def sortStack(self, stack: list[int]) -> list[int]:
        def sortedInsert(stack: list[int], val: int) -> None:
            if not stack or stack[-1] <= val:
                stack.append(val); return
            top = stack.pop()
            sortedInsert(stack, val)
            stack.append(top)

        def sort(stack: list[int]) -> None:
            if not stack: return
            top = stack.pop()
            sort(stack)
            sortedInsert(stack, top)

        sort(stack)
        return stack

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Sort a stack using Recursion' executed.")
    print(sol.sortStack([3, 1, 4, 1, 5]))
