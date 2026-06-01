# ============================================================
# Day   : 19
# Ques  : 85
# Topic : Backtracking
# Title : Longest Possible Route in a Matrix with Hurdles
# Time Complexity  : O(4^(N*M))
# Space Complexity : O(N*M)
# ============================================================

class Solution:
    def findLongestPath(self, mat: list[list[int]], sr: int, sc: int, dr: int, dc: int) -> int:
        rows, cols = len(mat), len(mat[0])
        self.max_dist = -1

        def dfs(r: int, c: int, dist: int, visited: list[list[bool]]):
            if r == dr and c == dc:
                self.max_dist = max(self.max_dist, dist); return
            for nr, nc in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
                if 0 <= nr < rows and 0 <= nc < cols and mat[nr][nc] and not visited[nr][nc]:
                    visited[nr][nc] = True
                    dfs(nr, nc, dist + 1, visited)
                    visited[nr][nc] = False

        vis = [[False]*cols for _ in range(rows)]
        vis[sr][sc] = True
        dfs(sr, sc, 0, vis)
        return self.max_dist

if __name__ == "__main__":
    sol = Solution()
    mat = [[1,1,1,1,1,1,1,1,1,1],
           [1,1,0,1,1,0,1,1,0,1],
           [1,1,1,1,1,1,1,1,1,1]]
    print(f"Optimal solution for 'Longest Possible Route in a Matrix with Hurdles' executed.")
    print(sol.findLongestPath(mat, 0, 0, 1, 7))
