# ============================================================
# Day   : 39
# Ques  : 170
# Topic : Greedy
# Title : Lexicographically smallest array-k consecutive swaps
# Time Complexity  : O(N^2)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def findSmallest(self, s: str, k: int) -> str:
        # Greedily bring smallest char as far left as possible within k swaps
        arr = list(s)
        n = len(arr)
        for i in range(n):
            if k == 0: break
            min_idx = i
            for j in range(i + 1, min(i + k + 1, n)):
                if arr[j] < arr[min_idx]:
                    min_idx = j
            for j in range(min_idx, i, -1):
                arr[j], arr[j - 1] = arr[j - 1], arr[j]
            k -= (min_idx - i)
        return "".join(arr)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Lexicographically smallest array-k consecutive swaps' executed.")
    print(sol.findSmallest("dcab", 2))
