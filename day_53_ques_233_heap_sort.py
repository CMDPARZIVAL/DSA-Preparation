# ============================================================
# Day   : 53
# Ques  : 233
# Topic : Heaps & Hashing
# Title : Heap Sort
# Time Complexity  : O(N log N)
# Space Complexity : O(1)
# ============================================================

class Solution:
    def heapSort(self, arr: list[int]) -> list[int]:
        n = len(arr)

        def heapify(arr, n, i):
            largest = i
            l, r = 2*i+1, 2*i+2
            if l < n and arr[l] > arr[largest]: largest = l
            if r < n and arr[r] > arr[largest]: largest = r
            if largest != i:
                arr[i], arr[largest] = arr[largest], arr[i]
                heapify(arr, n, largest)

        # Build max heap
        for i in range(n//2-1, -1, -1):
            heapify(arr, n, i)
        # Extract elements
        for i in range(n-1, 0, -1):
            arr[0], arr[i] = arr[i], arr[0]
            heapify(arr, i, 0)
        return arr

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Heap Sort' executed.")
    print(sol.heapSort([12, 11, 13, 5, 6, 7]))
