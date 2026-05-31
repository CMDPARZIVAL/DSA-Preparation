# ============================================================
# Day   : 18
# Ques  : 81
# Topic : Searching & Sorting
# Title : Minimum Swaps to Sort
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def minSwaps(self, arr: list[int]) -> int:
        # Graph cycle detection: each cycle of length L needs (L-1) swaps
        n = len(arr)
        indexed = sorted(enumerate(arr), key=lambda x: x[1])
        visited = [False] * n
        swaps = 0
        for i in range(n):
            if visited[i] or indexed[i][0] == i:
                continue
            cycle = 0
            j = i
            while not visited[j]:
                visited[j] = True
                j = indexed[j][0]
                cycle += 1
            swaps += cycle - 1
        return swaps

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimum Swaps to Sort' executed.")
    print(sol.minSwaps([4, 3, 2, 1]))
