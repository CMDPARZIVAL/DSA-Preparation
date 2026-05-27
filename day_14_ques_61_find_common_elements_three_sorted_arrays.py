# ============================================================
# Day   : 14
# Ques  : 61
# Topic : Searching & Sorting
# Title : find common elements three sorted arrays
# Time Complexity  : O(N1 + N2 + N3)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def commonElements(self, a: list[int], b: list[int], c: list[int]) -> list[int]:
        # Three-pointer technique on sorted arrays
        i = j = k = 0
        result = []
        while i < len(a) and j < len(b) and k < len(c):
            if a[i] == b[j] == c[k]:
                result.append(a[i])
                i += 1; j += 1; k += 1
            elif a[i] <= b[j] and a[i] <= c[k]:
                i += 1
            elif b[j] <= a[i] and b[j] <= c[k]:
                j += 1
            else:
                k += 1
        return result

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'find common elements three sorted arrays' executed.")
    print(sol.commonElements([1,5,10,20,40,80],[6,7,20,80,100],[3,4,15,20,30,70,80,120]))
