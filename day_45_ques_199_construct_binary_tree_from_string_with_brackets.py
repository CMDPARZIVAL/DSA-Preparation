# ============================================================
# Day   : 45
# Ques  : 199
# Topic : Binary Trees
# Title : Construct Binary Tree from String with Brackets
# Time Complexity  : O(N)
# Space Complexity : O(H)
# ============================================================

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right

class Solution:
    def str2tree(self, s: str) -> TreeNode:
        if not s: return None
        stack = []
        i = 0
        while i < len(s):
            if s[i] == "(":
                i += 1
            elif s[i] == ")":
                stack.pop()
                i += 1
            else:
                j = i
                if s[j] == "-": j += 1
                while j < len(s) and s[j].isdigit(): j += 1
                node = TreeNode(int(s[i:j]))
                if stack:
                    parent = stack[-1]
                    if not parent.left:
                        parent.left = node
                    else:
                        parent.right = node
                stack.append(node)
                i = j
        return stack[0] if stack else None

if __name__ == "__main__":
    sol = Solution()
    root = sol.str2tree("4(2(3)(1))(6(5))")
    print(f"Optimal solution for 'Construct Binary Tree from String with Brackets' executed.")
    print("Tree constructed successfully.")
