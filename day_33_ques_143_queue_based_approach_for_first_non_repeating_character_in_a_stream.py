# ============================================================
# Day   : 33
# Ques  : 143
# Topic : Stacks & Queues
# Title : Queue based approach for first non repeating character in a stream
# Time Complexity  : O(N * 26)
# Space Complexity : O(26)
# ============================================================

from collections import deque

class Solution:
    def firstNonRepeating(self, stream: str) -> str:
        # Queue stores candidates; freq map tracks counts
        freq = {}
        q = deque()
        result = []
        for ch in stream:
            freq[ch] = freq.get(ch, 0) + 1
            q.append(ch)
            while q and freq[q[0]] > 1:
                q.popleft()
            result.append(q[0] if q else "#")
        return "".join(result)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Queue based approach for first non repeating character in a stream' executed.")
    print(sol.firstNonRepeating("aabc"))
