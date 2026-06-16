# ============================================================
# Day   : 33
# Ques  : 145
# Topic : Stacks & Queues
# Title : Next larger Element
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def nextLargerElement(self, arr: list[int]) -> list[int]:
        # Monotonic decreasing stack
        n = len(arr)
        result = [-1] * n
        stack = []
        for i in range(n):
            while stack and arr[stack[-1]] < arr[i]:
                result[stack.pop()] = arr[i]
            stack.append(i)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Next larger Element' executed.")
    print(sol.nextLargerElement([4, 5, 2, 25]))
