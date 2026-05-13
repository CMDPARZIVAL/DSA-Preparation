# ============================================================
# Day   : 2
# Ques  : 8
# Topic : Arrays
# Title : Best time to Buy and Sell Stock
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        # Track minimum price seen so far and max profit
        min_price = float('inf')
        max_profit = 0
        for price in prices:
            min_price = min(min_price, price)
            max_profit = max(max_profit, price - min_price)
        return max_profit

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Best time to Buy and Sell Stock' executed.")
    print(sol.maxProfit([7, 1, 5, 3, 6, 4]))
