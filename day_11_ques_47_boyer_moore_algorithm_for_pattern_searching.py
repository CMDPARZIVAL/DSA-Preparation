# ============================================================
# Day   : 11
# Ques  : 47
# Topic : Strings
# Title : Boyer Moore Algorithm for Pattern Searching
# Time Complexity  : O(N*M) worst, O(N/M) best
# Space Complexity : O(M + alphabet)
# ============================================================

class Solution:
    def boyerMoore(self, text: str, pattern: str) -> list[int]:
        # Boyer-Moore bad character heuristic
        def bad_char_table(pat):
            table = {}
            for i, ch in enumerate(pat):
                table[ch] = i
            return table

        m, n = len(pattern), len(text)
        if m > n:
            return []
        bad = bad_char_table(pattern)
        result = []
        s = 0
        while s <= n - m:
            j = m - 1
            while j >= 0 and pattern[j] == text[s + j]:
                j -= 1
            if j < 0:
                result.append(s)
                s += m - bad.get(text[s + m], -1) if s + m < n else 1
            else:
                s += max(1, j - bad.get(text[s + j], -1))
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Boyer Moore Algorithm for Pattern Searching' executed.")
    print(sol.boyerMoore("ABAAABCD", "ABC"))
