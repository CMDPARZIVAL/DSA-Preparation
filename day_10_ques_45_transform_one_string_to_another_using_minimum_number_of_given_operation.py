# ============================================================
# Day   : 10
# Ques  : 45
# Topic : Strings
# Title : Transform One String to Another using Minimum Number of Given Operation
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def minOps(self, s1: str, s2: str) -> int:
        # Check if transformation is possible; if yes count ops using position tracking
        if sorted(s1) != sorted(s2):
            return -1
        n = len(s1)
        visited = [False] * n
        ops = 0
        for i in range(n):
            if not visited[i] and s1[i] != s2[i]:
                j = i
                cycle = 0
                while not visited[j]:
                    visited[j] = True
                    # find next position in s2
                    for k in range(n):
                        if not visited[k] and s2[k] == s1[j]:
                            j = k
                            break
                    cycle += 1
                ops += cycle - 1
        return ops

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Transform One String to Another using Minimum Number of Given Operation' executed.")
    print(sol.minOps("EACBD", "EABCD"))
