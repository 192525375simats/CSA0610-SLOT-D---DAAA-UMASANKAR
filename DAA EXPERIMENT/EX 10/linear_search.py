# Analysis of Linear Search
def linear_search(a, key):
    for i, x in enumerate(a):
        if x == key:
            return i, i + 1
    return -1, len(a)

a = [12, 45, 7, 23, 56, 89, 34]
print("Array:", a)
for label, key in (("Best", 12), ("Middle", 23), ("Worst", 34), ("Absent", 100)):
    i, c = linear_search(a, key)
    print(f"{label:<7} key={key:>3} index={i:>2} comparisons={c}")
n = len(a)
avg = sum(linear_search(a, k)[1] for k in a) / n
print(f"Average (successful) = {avg} = (n+1)/2 = {(n+1)/2}")
print("Best O(1), Average O(n), Worst O(n), Space O(1)")
