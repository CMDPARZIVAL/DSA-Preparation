# ============================================================
# Day   : 38
# Ques  : 166
# Topic : Greedy
# Title : Maximum length chain of pairs
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxChainLength(self, pairs: list[tuple[int, int]]) -> int:
        # Sort by second element (end); greedy activity selection
        pairs.sort(key=lambda x: x[1])
        count = 1
        cur_end = pairs[0][1]
        for start, end in pairs[1:]:
            if start > cur_end:
                count += 1
                cur_end = end
        return count

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Maximum length chain of pairs' executed.")
    print(sol.maxChainLength([(5,24),(39,60),(15,28),(27,40),(50,90)]))
