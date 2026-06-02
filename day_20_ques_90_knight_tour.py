# ============================================================
# Day   : 20
# Ques  : 90
# Topic : Backtracking
# Title : Knight Tour
# Time Complexity  : O(8^(N^2))
# Space Complexity : O(N^2)
# ============================================================

class Solution:
    def knightTour(self, n: int) -> list[list[int]]:
        board = [[-1] * n for _ in range(n)]
        moves = [(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]

        def isValid(r: int, c: int) -> bool:
            return 0 <= r < n and 0 <= c < n and board[r][c] == -1

        def solve(r: int, c: int, move_num: int) -> bool:
            if move_num == n * n:
                return True
            for dr, dc in moves:
                nr, nc = r + dr, c + dc
                if isValid(nr, nc):
                    board[nr][nc] = move_num
                    if solve(nr, nc, move_num + 1):
                        return True
                    board[nr][nc] = -1
            return False

        board[0][0] = 0
        if solve(0, 0, 1):
            return board
        return []

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Knight Tour' executed.")
    result = sol.knightTour(5)
    for row in result:
        print(row)
