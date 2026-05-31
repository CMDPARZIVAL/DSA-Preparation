# ============================================================
# Day   : 18
# Ques  : 82
# Topic : Backtracking
# Title : Backtracking Set 2 Rat in a Maze
# Time Complexity  : O(4^(N*N))
# Space Complexity : O(N*N)
# ============================================================

class Solution:
    def findPaths(self, maze: list[list[int]]) -> list[str]:
        n = len(maze)
        result = []

        def dfs(r: int, c: int, path: str, visited: list[list[bool]]):
            if r == n - 1 and c == n - 1:
                result.append(path); return
            for dr, dc, ch in [(-1,0,"U"),(1,0,"D"),(0,-1,"L"),(0,1,"R")]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n and maze[nr][nc] == 1 and not visited[nr][nc]:
                    visited[nr][nc] = True
                    dfs(nr, nc, path + ch, visited)
                    visited[nr][nc] = False

        if maze[0][0] == 1:
            vis = [[False]*n for _ in range(n)]
            vis[0][0] = True
            dfs(0, 0, "", vis)
        return sorted(result)

if __name__ == "__main__":
    sol = Solution()
    maze = [[1,0,0,0],[1,1,0,1],[1,1,0,0],[0,1,1,1]]
    print(f"Optimal solution for 'Backtracking Set 2 Rat in a Maze' executed.")
    print(sol.findPaths(maze))
