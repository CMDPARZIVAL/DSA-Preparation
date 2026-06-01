# ============================================================
# Day   : 19
# Ques  : 86
# Topic : Backtracking
# Title : Printing all solutions in N-Queen Problem
# Time Complexity  : O(N!)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        result = []
        cols = set(); diag1 = set(); diag2 = set()
        board = [["." ] * n for _ in range(n)]

        def backtrack(row: int):
            if row == n:
                result.append(["".join(r) for r in board]); return
            for col in range(n):
                if col in cols or (row - col) in diag1 or (row + col) in diag2:
                    continue
                cols.add(col); diag1.add(row - col); diag2.add(row + col)
                board[row][col] = "Q"
                backtrack(row + 1)
                board[row][col] = "."
                cols.discard(col); diag1.discard(row - col); diag2.discard(row + col)

        backtrack(0)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Printing all solutions in N-Queen Problem' executed.")
    solutions = sol.solveNQueens(4)
    print(f"Total solutions for N=4: {len(solutions)}")
