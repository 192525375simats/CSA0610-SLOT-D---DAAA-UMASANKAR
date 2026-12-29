# Big-O notation: f(n) <= c*g(n) for all n >= n0
def f(n): return 3*n*n + 5*n + 2
c, n0 = 4, 6

print(f"{'n':>6} {'f(n)':>10} {'c*n^2':>10}  holds")
for n in (1, 5, 6, 10, 100, 1000):
    print(f"{n:>6} {f(n):>10} {c*n*n:>10}  {f(n) <= c*n*n}")
print("Checked 6..10000:", all(f(n) <= c*n*n for n in range(n0, 10001)))
print("Since n^2 >= 5n+2 for n >= 6, f(n) = O(n^2) with c=4, n0=6")
