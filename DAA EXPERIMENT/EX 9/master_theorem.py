# Master theorem: T(n) = a*T(n/b) + Theta(n^d)
import math

def master(a, b, d):
    c = math.log(a, b)
    if math.isclose(d, c):
        return f"Case 2: Theta(n^{d} log n)"
    if d < c:
        return f"Case 1: Theta(n^{c:.3f})"
    return f"Case 3: Theta(n^{d})"

for name, a, b, d in [("Binary search", 1, 2, 0), ("Merge sort", 2, 2, 1),
                      ("Karatsuba", 3, 2, 1), ("Strassen", 7, 2, 2),
                      ("T=3T(n/4)+n^2", 3, 4, 2)]:
    print(f"{name:<14} a={a} b={b} d={d} -> {master(a, b, d)}")
