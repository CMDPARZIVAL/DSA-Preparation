# ============================================================
# Day   : 36
# Ques  : 157
# Topic : Greedy
# Title : Greedy algorithm to find minimum number of coins
# Time Complexity  : O(N log N + V)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def minCoins(self, coins: list[int], amount: int) -> list[int]:
        # Greedy: always pick largest coin <= remaining amount
        coins.sort(reverse=True)
        result = []
        for coin in coins:
            while amount >= coin:
                result.append(coin)
                amount -= coin
        return result if amount == 0 else []

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Greedy algorithm to find minimum number of coins' executed.")
    print(sol.minCoins([1, 2, 5, 10, 20, 50, 100, 500, 1000], 93))
