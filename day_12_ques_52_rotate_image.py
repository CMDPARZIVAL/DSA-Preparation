# ============================================================
# Day   : 12
# Ques  : 52
# Topic : 2D Arrays
# Title : Rotate Image
# Time Complexity  : O(N^2)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        # Transpose then reverse each row for 90-degree clockwise rotation
        n = len(matrix)
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for row in matrix:
            row.reverse()

if __name__ == "__main__":
    sol = Solution()
    m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    sol.rotate(m)
    print(f"Optimal solution for 'Rotate Image' executed.")
    print(m)
