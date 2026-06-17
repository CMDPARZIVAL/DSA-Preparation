# ============================================================
# Day   : 34
# Ques  : 149
# Topic : Stacks & Queues
# Title : Circular-tour
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def tour(self, petrol: list[int], distance: list[int]) -> int:
        # Greedy: track surplus; if deficit, restart from next station
        n = len(petrol)
        start = deficit = surplus = 0
        for i in range(n):
            surplus += petrol[i] - distance[i]
            if surplus < 0:
                deficit += surplus
                surplus = 0
                start = i + 1
        return start if surplus + deficit >= 0 else -1

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Circular-tour' executed.")
    print(sol.tour([4, 6, 7, 4], [6, 5, 3, 5]))
