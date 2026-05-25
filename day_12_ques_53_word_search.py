# ============================================================
# Day   : 12
# Ques  : 53
# Topic : 2D Arrays
# Title : Word Search
# Time Complexity  : O(N * M * 4^L) where L = word length
# Space Complexity : O(L)
# ============================================================

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        # DFS backtracking from every cell
        rows, cols = len(board), len(board[0])

        def dfs(r: int, c: int, idx: int) -> bool:
            if idx == len(word):
                return True
            if r < 0 or r >= rows or c < 0 or c >= cols or board[r][c] != word[idx]:
                return False
            tmp = board[r][c]
            board[r][c] = "#"
            found = (dfs(r + 1, c, idx + 1) or dfs(r - 1, c, idx + 1) or
                     dfs(r, c + 1, idx + 1) or dfs(r, c - 1, idx + 1))
            board[r][c] = tmp
            return found

        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True
        return False

if __name__ == "__main__":
    sol = Solution()
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    print(f"Optimal solution for 'Word Search' executed.")
    print(sol.exist(board, "ABCCED"))
