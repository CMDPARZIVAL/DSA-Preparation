# ============================================================
# Day   : 23
# Ques  : 102
# Topic : Backtracking
# Title : Arithmetic Expressions
# Time Complexity  : O(N * 3^N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def addOperators(self, num: str, target: int) -> list[str]:
        result = []

        def backtrack(idx: int, path: str, value: int, last: int):
            if idx == len(num):
                if value == target:
                    result.append(path); return
                return
            for i in range(idx, len(num)):
                curr_str = num[idx:i+1]
                curr = int(curr_str)
                if i == idx and num[idx] == "0" and i != idx:
                    break
                if idx == 0:
                    backtrack(i+1, curr_str, curr, curr)
                else:
                    backtrack(i+1, path + "+" + curr_str, value + curr, curr)
                    backtrack(i+1, path + "-" + curr_str, value - curr, -curr)
                    backtrack(i+1, path + "*" + curr_str, value - last + last * curr, last * curr)

        backtrack(0, "", 0, 0)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Arithmetic Expressions' executed.")
    print(sol.addOperators("123", 6))
