# ============================================================
# Day   : 11
# Ques  : 50
# Topic : 2D Arrays
# Title : Set Matrix Zeroes
# Time Complexity  : O(N*M)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        # Use first row/col as markers; handle them separately
        rows, cols = len(matrix), len(matrix[0])
        first_row_zero = any(matrix[0][j] == 0 for j in range(cols))
        first_col_zero = any(matrix[i][0] == 0 for i in range(rows))
        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0
                    matrix[0][j] = 0
        for i in range(1, rows):
            for j in range(1, cols):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0
        if first_row_zero:
            for j in range(cols):
                matrix[0][j] = 0
        if first_col_zero:
            for i in range(rows):
                matrix[i][0] = 0

if __name__ == "__main__":
    sol = Solution()
    m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    sol.setZeroes(m)
    print(f"Optimal solution for 'Set Matrix Zeroes' executed.")
    print(m)
