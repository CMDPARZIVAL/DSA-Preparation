# ============================================================
# Day   : 37
# Ques  : 161
# Topic : Greedy
# Title : Minimum cost for acquiring all coins with k extra coins allowed with every coin
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def minCost(self, coins: list[int], k: int) -> int:
        # Sort descending; buy every (k+1)th coin, rest are free
        coins.sort(reverse=True)
        total = 0
        i = 0
        while i < len(coins):
            total += coins[i]
            i += k + 1
        return total

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Minimum cost for acquiring all coins with k extra coins allowed with every coin' executed.")
    print(sol.minCost([100, 90, 85, 75, 55, 30, 10], 1))
