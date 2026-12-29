# Mathematical analysis of recursive algorithms
def factorial(n):
    """returns (n!, multiplications):  M(n) = M(n-1) + 1, M(0) = 0"""
    if n == 0:
        return 1, 0
    v, m = factorial(n - 1)
    return v * n, m + 1

def hanoi(n):
    """moves:  M(n) = 2M(n-1) + 1, M(1) = 1"""
    return 1 if n == 1 else 2 * hanoi(n - 1) + 1

for n in (3, 5, 10):
    v, m = factorial(n)
    print(f"factorial({n})={v} multiplications={m} -> O(n)")
for n in (3, 5, 10):
    print(f"hanoi({n}) moves={hanoi(n)} 2^n-1={2**n-1} -> O(2^n)")
