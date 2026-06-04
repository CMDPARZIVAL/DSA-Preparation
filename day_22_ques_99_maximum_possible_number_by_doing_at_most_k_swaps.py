# ============================================================
# Day   : 22
# Ques  : 99
# Topic : Backtracking
# Title : Maximum Possible Number by doing at most K swaps
# Time Complexity  : O(N! / (N-K)!)
# Space Complexity : O(N*K)
# ============================================================

class Solution:
    def findMaximumNum(self, s: str, k: int) -> str:
        self.max_num = s

        def solve(num: list[str], swaps: int, start: int):
            if swaps == 0 or start == len(num):
                return
            max_digit = max(num[start:])
            if num[start] < max_digit:
                for i in range(len(num) - 1, start, -1):
                    if num[i] == max_digit:
                        num[start], num[i] = num[i], num[start]
                        curr = "".join(num)
                        if curr > self.max_num:
                            self.max_num = curr
                        solve(num, swaps - 1, start + 1)
                        num[start], num[i] = num[i], num[start]
                        break
            else:
                solve(num, swaps, start + 1)

        solve(list(s), k, 0)
        return self.max_num

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Maximum Possible Number by doing at most K swaps' executed.")
    print(sol.findMaximumNum("1234567", 4))
