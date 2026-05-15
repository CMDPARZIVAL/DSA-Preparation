# ============================================================
# Day   : 4
# Ques  : 20
# Topic : Arrays
# Title : Merge Overlapping Intervals
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        # Sort by start, then greedily merge
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                merged[-1][1] = max(merged[-1][1], end)
            else:
                merged.append([start, end])
        return merged

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Merge Overlapping Intervals' executed.")
    print(sol.merge([[1, 3], [2, 6], [8, 10], [15, 18]]))
