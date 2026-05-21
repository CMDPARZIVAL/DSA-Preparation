# ============================================================
# Day   : 10
# Ques  : 44
# Topic : Strings
# Title : Rabin-Karp Algorithm for Pattern Searching
# Time Complexity  : O(N + M) average
# Space Complexity : O(1)
# ============================================================

class Solution:
    def rabinKarp(self, text: str, pattern: str) -> list[int]:
        # Rolling hash approach for pattern matching
        d, q = 256, 101
        m, n = len(pattern), len(text)
        if m > n:
            return []
        h = pow(d, m - 1, q)
        p_hash = t_hash = 0
        result = []
        for i in range(m):
            p_hash = (d * p_hash + ord(pattern[i])) % q
            t_hash = (d * t_hash + ord(text[i])) % q
        for i in range(n - m + 1):
            if p_hash == t_hash:
                if text[i:i + m] == pattern:
                    result.append(i)
            if i < n - m:
                t_hash = (d * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % q
                if t_hash < 0:
                    t_hash += q
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Rabin-Karp Algorithm for Pattern Searching' executed.")
    print(sol.rabinKarp("GEEKS FOR GEEKS", "GEEK"))
