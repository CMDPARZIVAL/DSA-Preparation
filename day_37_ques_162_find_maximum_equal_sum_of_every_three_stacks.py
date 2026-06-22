# ============================================================
# Day   : 37
# Ques  : 162
# Topic : Greedy
# Title : Find maximum equal sum of every three stacks
# Time Complexity  : O(N1 + N2 + N3)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def maxEqualSum(self, s1: list[int], s2: list[int], s3: list[int]) -> int:
        # Pop from the stack with the largest sum until all equal
        sum1, sum2, sum3 = sum(s1), sum(s2), sum(s3)
        i = j = k = 0
        while True:
            if i == len(s1) or j == len(s2) or k == len(s3):
                return 0
            if sum1 == sum2 == sum3:
                return sum1
            if sum1 >= sum2 and sum1 >= sum3:
                sum1 -= s1[i]; i += 1
            elif sum2 >= sum1 and sum2 >= sum3:
                sum2 -= s2[j]; j += 1
            else:
                sum3 -= s3[k]; k += 1

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Find maximum equal sum of every three stacks' executed.")
    print(sol.maxEqualSum([3,2,1,1,1],[4,3,2],[1,1,4,1]))
