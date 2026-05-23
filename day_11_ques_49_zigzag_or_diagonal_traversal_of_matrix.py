# ============================================================
# Day   : 11
# Ques  : 49
# Topic : 2D Arrays
# Title : Zigzag (or diagonal) Traversal of Matrix
# Time Complexity  : O(N*M)
# Space Complexity : O(N*M)
# ============================================================

class Solution:
    def zigzagTraversal(self, matrix: list[list[int]]) -> list[int]:
        # Traverse diagonals alternating direction
        if not matrix:
            return []
        rows, cols = len(matrix), len(matrix[0])
        result = []
        for d in range(rows + cols - 1):
            if d % 2 == 0:
                r = min(d, rows - 1)
                c = d - r
                while r >= 0 and c < cols:
                    result.append(matrix[r][c])
                    r -= 1; c += 1
            else:
                c = min(d, cols - 1)
                r = d - c
                while c >= 0 and r < rows:
                    result.append(matrix[r][c])
                    r += 1; c -= 1
        return result

if __name__ == "__main__":
    sol = Solution()
    matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    print(f"Optimal solution for 'Zigzag (or diagonal) Traversal of Matrix' executed.")
    print(sol.zigzagTraversal(matrix))
