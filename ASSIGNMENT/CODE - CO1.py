from math import log2, floor, ceil

n = 1_000_000
L = log2(n)

# M2 check for n = 1024
i, audits = 1, 0
while i < 1024:
    audits += i
    i *= 2
print("M2 audits for n=1024:", audits)

# Operation counts for n = 1,000,000
modules = {
    "M1 Duplicate":   n*(n-1)/2,
    "M2 Rate limit":  2**ceil(L) - 1,
    "S2 Search":      floor(L) + 1,
    "M4 Current":     2*n*n - n,
    "M4 Redesign":    n*L + n,
    "M5 Analytics":   n*L*(L+1)/2 + n,
    "M5 Report":      3*n*n + 10*n*L + 50,
}

for name, ops in modules.items():
    t = ops / 1e8
    print(f"{name:<14} ops={ops:.2e}  time={t:.3g}s  {'PASS' if t <= 600 else 'FAIL'}")
