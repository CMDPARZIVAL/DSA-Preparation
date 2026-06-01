# ============================================================
# Day   : 19
# Ques  : 87
# Topic : Backtracking
# Title : Solve the Sudoku
# Time Complexity  : O(9^(N*N)) worst
# Space Complexity : O(N*N)
# ============================================================

class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        def isValid(r: int, c: int, ch: str) -> bool:
            box_r, box_c = (r // 3) * 3, (c // 3) * 3
            for i in range(9):
                if board[r][i] == ch: return False
                if board[i][c] == ch: return False
                if board[box_r + i//3][box_c + i%3] == ch: return False
            return True

        def solve() -> bool:
            for r in range(9):
                for c in range(9):
                    if board[r][c] == ".":
                        for ch in "123456789":
                            if isValid(r, c, ch):
                                board[r][c] = ch
                                if solve(): return True
                                board[r][c] = "."
                        return False
            return True

        solve()

if __name__ == "__main__":
    sol = Solution()
    board = [["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],[".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]
    sol.solveSudoku(board)
    print(f"Optimal solution for 'Solve the Sudoku' executed.")
    for row in board:
        print(row)
