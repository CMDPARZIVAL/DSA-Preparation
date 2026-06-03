# ============================================================
# Day   : 21
# Ques  : 95
# Topic : Backtracking
# Title : Find Shortest Safe Route in a Path with Landmines
# Time Complexity  : O(N*M)
# Space Complexity : O(N*M)
# ============================================================

from collections import deque

class Solution:
    def findShortestPath(self, mat: list[list[int]]) -> int:
        rows, cols = len(mat), len(mat[0])
        # Mark unsafe cells (adjacent to mines)
        safe = [[mat[r][c] for c in range(cols)] for r in range(rows)]
        for r in range(rows):
            for c in range(cols):
                if mat[r][c] == 0:
                    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1),(0,0)]:
                        nr, nc = r+dr, c+dc
                        if 0 <= nr < rows and 0 <= nc < cols:
                            safe[nr][nc] = 0
        # BFS from any safe cell in first column
        visited = [[False]*cols for _ in range(rows)]
        queue = deque()
        for r in range(rows):
            if safe[r][0] == 1:
                queue.append((r, 0, 1))
                visited[r][0] = True
        while queue:
            r, c, dist = queue.popleft()
            if c == cols - 1:
                return dist
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < rows and 0 <= nc < cols and safe[nr][nc] == 1 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    queue.append((nr, nc, dist+1))
        return -1

if __name__ == "__main__":
    sol = Solution()
    mat = [[1,1,1,1,1,1,1,1,1,1],
           [1,0,1,1,1,1,1,1,1,1],
           [1,1,1,0,1,1,1,1,1,1],
           [1,1,1,1,0,1,1,1,1,1],
           [1,1,1,1,1,1,1,1,1,1],
           [1,1,1,1,1,0,1,1,1,1],
           [1,0,1,1,1,1,1,1,0,1],
           [1,1,1,1,1,1,1,1,1,1],
           [1,1,1,1,1,1,1,1,1,1],
           [0,1,1,1,1,0,1,1,1,1]]
    print(f"Optimal solution for 'Find Shortest Safe Route in a Path with Landmines' executed.")
    print(sol.findShortestPath(mat))
