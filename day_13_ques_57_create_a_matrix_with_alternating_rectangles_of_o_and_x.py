# ============================================================
# Day   : 13
# Ques  : 57
# Topic : 2D Arrays
# Title : Create a Matrix with Alternating Rectangles of O and X
# Time Complexity  : O(N*M)
# Space Complexity : O(N*M)
# ============================================================

class Solution:
    def alternatingMatrix(self, n: int, m: int) -> list[list[str]]:
        # Fill concentric rectangles alternating X and O
        mat = [["" ] * m for _ in range(n)]
        top, bottom, left, right = 0, n - 1, 0, m - 1
        ch = "X"
        while top <= bottom and left <= right:
            for c in range(left, right + 1):
                mat[top][c] = mat[bottom][c] = ch
            for r in range(top, bottom + 1):
                mat[r][left] = mat[r][right] = ch
            top += 1; bottom -= 1; left += 1; right -= 1
            ch = "O" if ch == "X" else "X"
        return mat

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Create a Matrix with Alternating Rectangles of O and X' executed.")
    for row in sol.alternatingMatrix(4, 4):
        print(row)
