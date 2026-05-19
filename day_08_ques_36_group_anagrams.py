# ============================================================
# Day   : 8
# Ques  : 36
# Topic : Strings
# Title : Group Anagrams
# Time Complexity  : O(N * K log K) where K = max string length
# Space Complexity : O(N * K)
# ============================================================

from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # Use sorted string as key for grouping
        groups = defaultdict(list)
        for s in strs:
            groups[tuple(sorted(s))].append(s)
        return list(groups.values())

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Group Anagrams' executed.")
    print(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
