# Mathematical analysis of iterative algorithms
def max_element(a):
    best, comparisons = a[0], 0
    for x in a[1:]:
        comparisons += 1
        if x > best:
            best = x
    return best, comparisons

def all_pairs(n):
    ops = 0
    for i in range(n):
        for j in range(i + 1, n):
            ops += 1
    return ops

print("Max element: C(n) = n-1 = O(n)")
for n in (10, 100, 1000):
    print(f"  n={n} comparisons={max_element(list(range(n)))[1]}")
print("All pairs: C(n) = n(n-1)/2 = O(n^2)")
for n in (10, 100, 1000):
    print(f"  n={n} counted={all_pairs(n)} formula={n*(n-1)//2}")
