# ============================================================
# Day   : 7
# Ques  : 32
# Topic : Strings
# Title : Convert a Sentence into its Equivalent Mobile Numeric Keypad Sequence
# Time Complexity  : O(N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def printSequence(self, s: str) -> str:
        # Map each letter to its keypad presses
        keypad = ["2", "22", "222", "3", "33", "333",
                  "4", "44", "444", "5", "55", "555",
                  "6", "66", "666", "7", "77", "777", "7777",
                  "8", "88", "888", "9", "99", "999", "9999"]
        result = []
        for ch in s.upper():
            if ch == " ":
                result.append("0")
            else:
                result.append(keypad[ord(ch) - ord('A')])
        return " ".join(result)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Convert a Sentence into its Equivalent Mobile Numeric Keypad Sequence' executed.")
    print(sol.printSequence("HELLO WORLD"))
