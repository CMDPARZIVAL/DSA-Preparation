# ============================================================
# Day   : 35
# Ques  : 152
# Topic : Stacks & Queues
# Title : Iterative tower of hanoi
# Time Complexity  : O(2^N)
# Space Complexity : O(N)
# ============================================================

class Solution:
    def towerOfHanoiIterative(self, n: int) -> list[tuple[int, str, str]]:
        # Iterative solution using explicit stacks
        moves = []
        source, aux, dest = "A", "B", "C"
        if n % 2 == 0:
            aux, dest = dest, aux
        total = (1 << n) - 1
        src_stack, dst_stack, aux_stack = list(range(n, 0, -1)), [], []

        def move(fr, fr_name, to, to_name):
            if fr and (not to or fr[-1] < to[-1]):
                to.append(fr.pop())
                moves.append((to[-1], fr_name, to_name))
            else:
                fr.append(to.pop())
                moves.append((fr[-1], to_name, fr_name))

        for i in range(1, total + 1):
            if i % 3 == 1:
                move(src_stack, source, dst_stack, dest)
            elif i % 3 == 2:
                move(src_stack, source, aux_stack, aux)
            elif i % 3 == 0:
                move(dst_stack, dest, aux_stack, aux)
        return moves

if __name__ == "__main__":
    sol = Solution()
    print(f"Optimal solution for 'Iterative tower of hanoi' executed.")
    moves = sol.towerOfHanoiIterative(3)
    for m in moves:
        print(f"Move disk {m[0]} from {m[1]} to {m[2]}")
