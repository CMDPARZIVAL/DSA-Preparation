# ============================================================
# Day   : 9
# Ques  : 39
# Topic : Strings
# Title : Next Permutation (String)
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def nextPermutation(self, s: str) -> str:
        # Same logic as array next permutation applied to string
        arr = list(s)
        n = len(arr)
        i = n - 2
        while i >= 0 and arr[i] >= arr[i + 1]:
            i -= 1
        if i >= 0:
            j = n - 1
            while arr[j] <= arr[i]:
                j -= 1
            arr[i], arr[j] = arr[j], arr[i]
        arr[i + 1:] = arr[i + 1:][::-1]
        return "".join(arr)

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Next Permutation' executed.")
    print(sol.nextPermutation("abdc"))
