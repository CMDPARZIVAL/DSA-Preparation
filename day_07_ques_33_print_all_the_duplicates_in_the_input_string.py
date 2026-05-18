# ============================================================
# Day   : 7
# Ques  : 33
# Topic : Strings
# Title : Print all the Duplicates in the Input String
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def printDuplicates(self, s: str) -> list[str]:
        # Frequency array for lowercase letters
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        return [chr(i + ord('a')) for i in range(26) if freq[i] > 1]

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Print all the Duplicates in the Input String' executed.")
    print(sol.printDuplicates("geeksforgeeks"))
