# ============================================================
# Day   : 18
# Ques  : 79
# Topic : Searching & Sorting
# Title : Aggressive Cows
# Time Complexity  : O(N log N + N log(max_dist))
# Space Complexity : O(1)
# ============================================================

class Solution:
    def aggressiveCows(self, stalls: list[int], k: int) -> int:
        # Binary search on answer (minimum distance); check feasibility
        stalls.sort()

        def canPlace(min_dist: int) -> bool:
            count, last = 1, stalls[0]
            for s in stalls[1:]:
                if s - last >= min_dist:
                    count += 1
                    last = s
            return count >= k

        lo, hi = 1, stalls[-1] - stalls[0]
        ans = 0
        while lo <= hi:
            mid = (lo + hi) // 2
            if canPlace(mid):
                ans = mid
                lo = mid + 1
            else:
                hi = mid - 1
        return ans

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Aggressive Cows' executed.")
    print(sol.aggressiveCows([1, 2, 8, 4, 9], 3))
