# ============================================================
# Day   : 34
# Ques  : 148
# Topic : Stacks & Queues
# Title : Next smaller element
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def nextSmallerElement(self, arr: list[int]) -> list[int]:
        # Monotonic increasing stack
        result = [-1] * len(arr)
        stack = []
        for i in range(len(arr)):
            while stack and arr[stack[-1]] > arr[i]:
                result[stack.pop()] = arr[i]
            stack.append(i)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Next smaller element' executed.")
    print(sol.nextSmallerElement([4, 8, 5, 2, 25]))
