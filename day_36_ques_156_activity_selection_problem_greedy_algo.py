# ============================================================
# Day   : 36
# Ques  : 156
# Topic : Greedy
# Title : Activity selection problem greedy algo
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def activitySelection(self, start: list[int], end: list[int]) -> list[int]:
        # Sort by end time; greedily pick non-overlapping activities
        n = len(start)
        activities = sorted(range(n), key=lambda i: end[i])
        result = [activities[0]]
        last_end = end[activities[0]]
        for i in range(1, n):
            idx = activities[i]
            if start[idx] >= last_end:
                result.append(idx)
                last_end = end[idx]
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Activity selection problem greedy algo' executed.")
    print(sol.activitySelection([1,3,0,5,8,5],[2,4,6,7,9,9]))
