# ============================================================
# Day   : 13
# Ques  : 58
# Topic : 2D Arrays
# Title : Maximum Size Rectangle of all 1s
# Time Complexity  : O(N*M)
# Space Complexity : O(M)
# ============================================================

class Solution:
    def maximalRectangle(self, matrix: list[list[str]]) -> int:
        # Convert to histogram heights and apply largest rectangle in histogram
        if not matrix:
            return 0
        cols = len(matrix[0])
        heights = [0] * cols
        max_area = 0

        def largestInHistogram(h: list[int]) -> int:
            stack, area = [], 0
            for i, val in enumerate(h + [0]):
                while stack and h[stack[-1]] >= val:
                    height = h[stack.pop()]
                    width = i if not stack else i - stack[-1] - 1
                    area = max(area, height * width)
                stack.append(i)
            return area

        for row in matrix:
            for j in range(cols):
                heights[j] = heights[j] + 1 if row[j] == "1" else 0
            max_area = max(max_area, largestInHistogram(heights))
        return max_area

if __name__ == "__main__":
    sol = Solution()
    m = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
    print(f"Optimal solution for 'Maximum Size Rectangle of all 1s' executed.")
    print(sol.maximalRectangle(m))
