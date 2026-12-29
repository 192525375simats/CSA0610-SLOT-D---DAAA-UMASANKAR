# Recursion tree method: T(n) = 3T(n/4) + n^2, T(1) = 1
def tree(n):
    total, level, size = 0, 0, n
    while size > 1:
        nodes = 3 ** level
        cost = nodes * size * size
        print(f"level {level}: nodes={nodes:>3} size={size:>4} cost={cost}")
        total += cost
        level, size = level + 1, size // 4
    print(f"leaves  : nodes={3**level:>3} size=   1 cost={3**level}")
    return total + 3 ** level

n = 256
print("Total =", tree(n))
print(f"Bound (16/13)*n^2 + leaves = {16/13*n*n + 81:.0f}")
print("Level costs fall by 3/16, so the root dominates: T(n) = Theta(n^2)")
