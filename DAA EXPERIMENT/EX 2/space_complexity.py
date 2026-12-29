# Space complexity of algorithms
import tracemalloc

def iterative_sum(n):            # O(1) auxiliary space
    s = 0
    for i in range(n):
        s += i
    return s

def build_list(n):               # O(n) auxiliary space
    return [i for i in range(n)]

def recursive_sum(n, depth=1):   # O(n) call stack
    """returns (sum, deepest stack depth)"""
    if n == 0:
        return 0, depth
    s, d = recursive_sum(n - 1, depth + 1)
    return s + n, d

def peak_bytes(f, n):
    tracemalloc.start()
    f(n)
    peak = tracemalloc.get_traced_memory()[1]
    tracemalloc.stop()
    return peak

print(f"{'n':>5} {'iterative bytes':>16} {'list bytes':>11} {'recursion frames':>17}")
for n in (100, 400, 800):
    print(f"{n:>5} {peak_bytes(iterative_sum, n):>16} {peak_bytes(build_list, n):>11} {recursive_sum(n)[1]:>17}")
print("Theory: iterative O(1), list O(n), recursive O(n)")
