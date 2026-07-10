# ============================================================
# Day   : 50
# Ques  : 222
# Topic : Binary Search Trees
# Title : Preorder to Postorder
# Time Complexity  : O(N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def preToPost(self, pre: list[int]) -> list[int]:
        # Recursively find left and right subtrees using BST property
        def solve(pre, lo, hi, post):
            if lo > hi: return
            root = pre[lo]
            # Find first element greater than root (start of right subtree)
            split = lo + 1
            while split <= hi and pre[split] <= root:
                split += 1
            solve(pre, lo + 1, split - 1, post)
            solve(pre, split, hi, post)
            post.append(root)

        post = []
        solve(pre, 0, len(pre) - 1, post)
        return post

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Preorder to Postorder' executed.")
    print(sol.preToPost([40, 30, 35, 80, 100]))
