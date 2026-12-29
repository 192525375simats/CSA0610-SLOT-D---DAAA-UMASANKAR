# Substitution method: T(n) = 2T(n/2) + n, T(1) = 1
import math

def T(n):
    return 1 if n == 1 else 2 * T(n // 2) + n

print("Guess: T(n) = n*log2(n) + n")
print("Induction step: 2[(n/2)log2(n/2) + n/2] + n = n*log2(n) + n")
print("Base case: T(1) = 1*0 + 1 = 1\n")
for k in range(0, 11, 2):
    n = 2 ** k
    guess = n * int(math.log2(n)) + n
    print(f"n={n:>5} T(n)={T(n):>6} guess={guess:>6} match={T(n) == guess}")
print("Therefore T(n) = Theta(n log n)")
