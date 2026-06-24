# ============================================================
# Day   : 39
# Ques  : 171
# Topic : Greedy
# Title : Problems-CHOCOLA
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def chocola(self, p: int, q: int, horizontal: list[int], vertical: list[int]) -> int:
        # Sort cuts descending; cost of each cut = cost * (pieces+1)
        horizontal.sort(reverse=True)
        vertical.sort(reverse=True)
        h_pieces = v_pieces = 1
        total = 0
        i = j = 0
        while i < len(horizontal) and j < len(vertical):
            if horizontal[i] >= vertical[j]:
                total += horizontal[i] * v_pieces
                h_pieces += 1; i += 1
            else:
                total += vertical[j] * h_pieces
                v_pieces += 1; j += 1
        while i < len(horizontal):
            total += horizontal[i] * v_pieces; i += 1
        while j < len(vertical):
            total += vertical[j] * h_pieces; j += 1
        return total

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Problems-CHOCOLA' executed.")
    print(sol.chocola(3, 4, [2, 1, 3], [4, 1, 2]))
