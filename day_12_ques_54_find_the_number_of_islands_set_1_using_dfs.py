# ============================================================
# Day   : 12
# Ques  : 54
# Topic : 2D Arrays
# Title : Find the Number of Islands | Set 1 (Using DFS)
# Time Complexity  : O(N*M)
# Space Complexity : O(N*M)
# ============================================================

class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        # DFS to sink each island when found
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])

        def dfs(r: int, c: int):
            if r < 0 or r >= rows or c < 0 or c >= cols or grid[r][c] != "1":
                return
            grid[r][c] = "0"
            for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                dfs(r + dr, c + dc)

        count = 0
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    dfs(r, c)
                    count += 1
        return count

if __name__ == "__main__":
    sol = Solution()
    grid = [["1","1","0","0"],["1","1","0","0"],["0","0","1","0"],["0","0","0","1"]]
    print(f"Optimal solution for 'Find the Number of Islands' executed.")
    print(sol.numIslands(grid))
