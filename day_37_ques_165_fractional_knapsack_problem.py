# ============================================================
# Day   : 37
# Ques  : 165
# Topic : Greedy
# Title : Fractional knapsack problem
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def fractionalKnapsack(self, capacity: float, items: list[tuple[float, float]]) -> float:
        # Sort by value/weight ratio descending
        items.sort(key=lambda x: x[0] / x[1], reverse=True)
        total_value = 0.0
        for value, weight in items:
            if capacity >= weight:
                total_value += value
                capacity -= weight
            else:
                total_value += value * (capacity / weight)
                break
        return total_value

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Fractional knapsack problem' executed.")
    print(sol.fractionalKnapsack(50, [(60,10),(100,20),(120,30)]))
