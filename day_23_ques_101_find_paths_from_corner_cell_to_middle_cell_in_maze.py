# ============================================================
# Day   : 23
# Ques  : 101
# Topic : Backtracking
# Title : Find paths from corner cell to middle cell in maze
# Time Complexity  : O(4^(N*N))
# Space Complexity : O(N*N)
# ============================================================

class Solution:
    def findPaths(self, n: int) -> list[list[tuple[int,int]]]:
        mid = n // 2
        result = []
        visited = [[False]*n for _ in range(n)]

        def dfs(r: int, c: int, path: list[tuple[int,int]]):
            if r == mid and c == mid:
                result.append(list(path)); return
            for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
                nr, nc = r+dr, c+dc
                if 0 <= nr < n and 0 <= nc < n and not visited[nr][nc]:
                    visited[nr][nc] = True
                    path.append((nr, nc))
                    dfs(nr, nc, path)
                    path.pop()
                    visited[nr][nc] = False

        for r, c in [(0,0),(0,n-1),(n-1,0),(n-1,n-1)]:
            visited[r][c] = True
            dfs(r, c, [(r,c)])
            visited[r][c] = False
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find paths from corner cell to middle cell in maze' executed.")
    paths = sol.findPaths(5)
    print(f"Total paths found: {len(paths)}")
