# ============================================================
# Day   : 21
# Ques  : 92
# Topic : Backtracking
# Title : Remove Invalid Parentheses
# Time Complexity  : O(2^N)
# Space Complexity : O(N)
# ============================================================

from collections import deque

class Solution:
    def removeInvalidParentheses(self, s: str) -> list[str]:
        # BFS level by level; stop at first level with valid strings
        def isValid(string: str) -> bool:
            count = 0
            for ch in string:
                if ch == "(": count += 1
                elif ch == ")":
                    if count == 0: return False
                    count -= 1
            return count == 0

        result = []
        visited = {s}
        queue = deque([s])
        found = False
        while queue:
            curr = queue.popleft()
            if isValid(curr):
                result.append(curr)
                found = True
            if found:
                continue
            for i in range(len(curr)):
                if curr[i] not in "()":
                    continue
                nxt = curr[:i] + curr[i+1:]
                if nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Remove Invalid Parentheses' executed.")
    print(sol.removeInvalidParentheses("()())()"))
