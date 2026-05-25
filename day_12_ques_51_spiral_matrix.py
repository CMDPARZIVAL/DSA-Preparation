# ============================================================
# Day   : 12
# Ques  : 51
# Topic : 2D Arrays
# Title : Spiral Matrix
# Time Complexity  : O(N*M)
# Space Complexity : O(N*M)
# ============================================================

class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        # Peel layers: top row, right col, bottom row, left col
        result = []
        while matrix:
            result += matrix.pop(0)
            if matrix and matrix[0]:
                for row in matrix:
                    result.append(row.pop())
            if matrix:
                result += matrix.pop()[::-1]
            if matrix and matrix[0]:
                for row in matrix[::-1]:
                    result.append(row.pop(0))
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Spiral Matrix' executed.")
    print(sol.spiralOrder([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
