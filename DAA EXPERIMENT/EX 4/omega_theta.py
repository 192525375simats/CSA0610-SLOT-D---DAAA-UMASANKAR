# Omega (lower bound) and Theta (tight bound)
def f(n): return 3*n*n + 5*n + 2
c1, c2, n0 = 3, 4, 6

print(f"{'n':>6} {'c1*n^2':>10} {'f(n)':>10} {'c2*n^2':>10}  holds")
for n in (6, 10, 100, 1000):
    print(f"{n:>6} {c1*n*n:>10} {f(n):>10} {c2*n*n:>10}  {c1*n*n <= f(n) <= c2*n*n}")
print("f(n) = Omega(n^2) with c=3, n0=1")
print("f(n) = Theta(n^2) with c1=3, c2=4, n0=6")
