# ============================================================
# Day   : 34
# Ques  : 146
# Topic : Stacks & Queues
# Title : Distance of nearest cell
# Time Complexity  : O(N*M)
# Space Complexity : O(N*M)
# ============================================================

from collections import deque

class Solution:
    def nearestCellWith1(self, grid: list[list[int]]) -> list[list[int]]:
        rows, cols = len(grid), len(grid[0])
        dist = [[float("inf")] * cols for _ in range(rows)]
        q = deque()
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    dist[r][c] = 0
                    q.append((r, c))
        while q:
            r, c = q.popleft()
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] > dist[r][c] + 1:
                    dist[nr][nc] = dist[r][c] + 1
                    q.append((nr, nc))
        return dist

if __name__ == "__main__":
    sol = Solution()
    grid = [[0, 0, 0], [0, 1, 0], [1, 0, 1]]
    print(f"Optimal solution for 'Distance of nearest cell' executed.")
    print(sol.nearestCellWith1(grid))
