# ============================================================
# Day   : 40
# Ques  : 177
# Topic : Greedy
# Title : Minimum Cost to cut a board into squares
# Time Complexity  : O(M log M + N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def minimumCostOfBreaking(self, X: list[int], Y: list[int]) -> int:
        # Greedy: always make the most expensive cut first
        X.sort(reverse=True)
        Y.sort(reverse=True)
        h_pieces = v_pieces = 1
        i = j = total = 0
        while i < len(X) and j < len(Y):
            if X[i] >= Y[j]:
                total += X[i] * v_pieces
                h_pieces += 1; i += 1
            else:
                total += Y[j] * h_pieces
                v_pieces += 1; j += 1
        while i < len(X):
            total += X[i] * v_pieces; i += 1
        while j < len(Y):
            total += Y[j] * h_pieces; j += 1
        return total

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimum Cost to cut a board into squares' executed.")
    print(sol.minimumCostOfBreaking([2,1,3],[1,2]))
