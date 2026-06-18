# ============================================================
# Day   : 35
# Ques  : 155
# Topic : Stacks & Queues
# Title : Find a tour that visits all stations
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def startStation(self, petrol: list[int], distance: list[int]) -> int:
        # Same as circular tour: greedy with running total
        n = len(petrol)
        start = total = curr = 0
        for i in range(n):
            diff = petrol[i] - distance[i]
            curr += diff
            total += diff
            if curr < 0:
                start = i + 1
                curr = 0
        return start if total >= 0 else -1

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find a tour that visits all stations' executed.")
    print(sol.startStation([4, 6, 7, 4], [6, 5, 3, 5]))
