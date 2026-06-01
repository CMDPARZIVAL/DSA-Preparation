# ============================================================
# Day   : 19
# Ques  : 84
# Topic : Backtracking
# Title : Crossword-Puzzle
# Time Complexity  : O(N*M * W) where W = number of words
# Space Complexity : O(N*M)
# ============================================================

class Solution:
    def solveCrossword(self, board: list[list[str]], words: list[str]) -> list[list[str]]:
        # Try placing each word at every empty slot (horizontal/vertical)
        def canPlace(r, c, word, dr, dc):
            for i, ch in enumerate(word):
                nr, nc = r + i*dr, c + i*dc
                if not (0 <= nr < len(board) and 0 <= nc < len(board[0])):
                    return False
                if board[nr][nc] not in ("+", ch):
                    return False
            return True

        def place(r, c, word, dr, dc, ch=None):
            for i in range(len(word)):
                board[r + i*dr][c + i*dc] = ch if ch else word[i]

        def solve(idx):
            if idx == len(words):
                return True
            word = words[idx]
            for r in range(len(board)):
                for c in range(len(board[0])):
                    for dr, dc in [(0, 1), (1, 0)]:
                        if canPlace(r, c, word, dr, dc):
                            original = [board[r + i*dr][c + i*dc] for i in range(len(word))]
                            place(r, c, word, dr, dc)
                            if solve(idx + 1):
                                return True
                            for i, ch in enumerate(original):
                                board[r + i*dr][c + i*dc] = ch
            return False

        solve(0)
        return board

if __name__ == "__main__":
    sol = Solution()
    board = [list("+-++"), list("+-++"), list("+---"), list("+-++")]
    print(f"Optimal solution for 'Crossword-Puzzle' executed.")
    print(sol.solveCrossword(board, ["DART"]))
