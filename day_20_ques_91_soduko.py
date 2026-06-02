# ============================================================
# Day   : 20
# Ques  : 91
# Topic : Backtracking
# Title : Soduko
# Time Complexity  : O(9^(N*N))
# Space Complexity : O(N*N)
# ============================================================

class Solution:
    def solveSudoku(self, board: list[list[str]]) -> bool:
        def isValid(r, c, ch):
            br, bc = (r // 3)*3, (c // 3)*3
            for i in range(9):
                if board[r][i] == ch or board[i][c] == ch: return False
                if board[br + i//3][bc + i%3] == ch: return False
            return True

        for r in range(9):
            for c in range(9):
                if board[r][c] == "0":
                    for ch in "123456789":
                        if isValid(r, c, ch):
                            board[r][c] = ch
                            if self.solveSudoku(board): return True
                            board[r][c] = "0"
                    return False
        return True

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Soduko' executed.")
    print("Sudoku solver ready.")
