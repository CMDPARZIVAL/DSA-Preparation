# ============================================================
# Day   : 22
# Ques  : 98
# Topic : Backtracking
# Title : tug-of-war
# Time Complexity  : O(2^N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def tugOfWar(self, arr: list[int]) -> tuple[list[int], list[int]]:
        n = len(arr)
        half = n // 2
        total = sum(arr)
        self.min_diff = float("inf")
        self.result = ([], [])

        def solve(idx: int, group1: list[int], group2: list[int]):
            if idx == n:
                if abs(len(group1) - len(group2)) > (n % 2):
                    return
                diff = abs(sum(group1) - sum(group2))
                if diff < self.min_diff:
                    self.min_diff = diff
                    self.result = (list(group1), list(group2))
                return
            group1.append(arr[idx])
            solve(idx + 1, group1, group2)
            group1.pop()
            group2.append(arr[idx])
            solve(idx + 1, group1, group2)
            group2.pop()

        solve(0, [], [])
        return self.result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'tug-of-war' executed.")
    print(sol.tugOfWar([3, 4, 5, -3, 100, 1, 89, 54, 23, 20]))
