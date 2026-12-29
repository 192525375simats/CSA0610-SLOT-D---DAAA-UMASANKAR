# Time complexity using the Frequency Count Method
def array_sum(a):
    c = {"total = 0": 0, "loop test": 0, "total += x": 0, "return": 0}
    total = 0; c["total = 0"] += 1
    for x in a:
        c["loop test"] += 1
        total += x; c["total += x"] += 1
    c["loop test"] += 1          # final test that ends the loop
    c["return"] += 1
    return total, c

for n in (5, 10, 100):
    total, c = array_sum(list(range(1, n + 1)))
    print(f"n={n} sum={total} counts={list(c.values())} f(n)={sum(c.values())} (2n+3={2*n+3})")
print("Time complexity: O(n)")
