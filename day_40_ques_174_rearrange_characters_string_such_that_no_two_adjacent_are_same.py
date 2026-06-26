# ============================================================
# Day   : 40
# Ques  : 174
# Topic : Greedy
# Title : Rearrange characters string such that no two adjacent are same
# Time Complexity  : O(N log N)
# Space Complexity : O(N)
# ============================================================

import heapq
from collections import Counter

class Solution:
    def rearrangeString(self, s: str) -> str:
        # Max-heap: always pick most frequent non-previous character
        freq = Counter(s)
        heap = [(-count, ch) for ch, count in freq.items()]
        heapq.heapify(heap)
        result = []
        prev_count, prev_ch = 0, ""
        while heap:
            count, ch = heapq.heappop(heap)
            result.append(ch)
            if prev_count < 0:
                heapq.heappush(heap, (prev_count, prev_ch))
            prev_count, prev_ch = count + 1, ch
        return "".join(result) if len(result) == len(s) else ""

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Rearrange characters string such that no two adjacent are same' executed.")
    print(sol.rearrangeString("aaabc"))
