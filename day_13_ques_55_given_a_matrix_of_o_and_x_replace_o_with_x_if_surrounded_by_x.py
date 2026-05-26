# ============================================================
# Day   : 13
# Ques  : 55
# Topic : 2D Arrays
# Title : Given a Matrix of 'O' and 'X', Replace 'O' with 'X' if Surrounded by 'X'
# Time Complexity  : O(N*M)
# Space Complexity : O(N*M)
# ============================================================

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        # Mark border-connected 'O's as safe, then flip the rest
        if not board:
            return
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int):
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != "O":
                return
            board[r][c] = "S"
            for dr, dc in [(1,0),(-1,0),(0,1),(0,-1)]:
                dfs(r + dr, c + dc)

        for r in range(rows):
            for c in [0, cols - 1]:
                dfs(r, c)
        for c in range(cols):
            for r in [0, rows - 1]:
                dfs(r, c)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"

if __name__ == "__main__":
    sol = Solution()
    b = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
    sol.solve(b)
    print(f"Optimal solution for 'Given a Matrix Replace O with X if Surrounded by X' executed.")
    print(b)
