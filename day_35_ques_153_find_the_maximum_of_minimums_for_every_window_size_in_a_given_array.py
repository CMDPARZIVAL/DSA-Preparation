# ============================================================
# Day   : 35
# Ques  : 153
# Topic : Stacks & Queues
# Title : Find the maximum of minimums for every window size in a given array
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def maxOfMin(self, arr: list[int]) -> list[int]:
        # For each element, find prev and next smaller using stacks
        n = len(arr)
        left = [-1] * n
        right = [n] * n
        stack = []
        for i in range(n):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            if stack:
                left[i] = stack[-1]
            stack.append(i)
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            if stack:
                right[i] = stack[-1]
            stack.append(i)
        ans = [0] * (n + 1)
        for i in range(n):
            window = right[i] - left[i] - 1
            ans[window] = max(ans[window], arr[i])
        for i in range(n - 1, 0, -1):
            ans[i] = max(ans[i], ans[i + 1])
        return ans[1:]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find the maximum of minimums for every window size in a given array' executed.")
    print(sol.maxOfMin([10, 20, 30, 50, 10, 70, 30]))
