import math, random, sys
from functools import lru_cache
RATE = 10**8          # assumed basic operations per second

def m1(items):                      # pairwise duplicate detector
    comps, dups = 0, set()
    for i in range(len(items) - 1):
        for j in range(i + 1, len(items)):
            comps += 1
            if items[i] == items[j]:
                dups.add(j)
    return comps, len(dups)

def m1_fast(items):                 # redesign: hash set
    seen, dups, ops = set(), 0, 0
    for key in items:
        ops += 1
        if key in seen: dups += 1
        else: seen.add(key)
    return ops, dups

def m2(n):
    i, ops = 1, 0
    while i < n:
        for j in range(i):
            ops += 1
        i *= 2
    return ops

def s1(a, key):
    for c, x in enumerate(a, 1):
        if x == key: return c
    return len(a)

def s2(a, key):
    lo, hi, c = 0, len(a) - 1, 0
    while lo <= hi:
        mid = (lo + hi) // 2
        c += 1
        if a[mid] == key: return c
        if a[mid] < key: lo = mid + 1
        else: hi = mid - 1
    return c

@lru_cache(None)
def T(n, a, logf):                  # T(n)=a*T(n/2)+f(n), T(1)=1
    if n == 1: return 1
    return a * T(n // 2, a, logf) + (n * int(math.log2(n)) if logf else n)

def part(k):
    if k == 1:
        print("M1 duplicate detector")
        print(f"{'n':>6}{'comparisons':>14}{'n(n-1)/2':>12}{'dups':>6}{'hash ops':>10}")
        random.seed(1)
        for n in (10, 100, 1000, 5000):
            x = [(f"item{random.randrange(n)}", "S1") for _ in range(n)]
            c, d = m1(x); h, d2 = m1_fast(x); assert d == d2
            print(f"{n:>6}{c:>14,}{n*(n-1)//2:>12,}{d:>6}{h:>10,}")
    if k == 2:
        print("M2 rate limiter")
        print(f"{'n':>9}{'audits':>11}{'2^ceil(lg n)-1':>17}{'n lg n':>13}")
        for n in (16, 1000, 1024, 100000, 1000000):
            f = 2**math.ceil(math.log2(n)) - 1
            print(f"{n:>9,}{m2(n):>11,}{f:>17,}{round(n*math.log2(n)):>13,}")
    if k == 3:
        n = 1_000_000; a = range(n)
        print("M3 search, n = 1,000,000")
        print("S1 best :", f"{s1(a, 0):,}")
        print("S1 worst:", f"{s1(a, -1):,}")
        print("S1 average, p=0.5:", f"{0.5*(n+1)/2 + 0.5*n:,.2f}")
        print("S2 best :", s2(a, (n-1)//2))
        print("S2 worst:", max(s2(a, -1), s2(a, n), s2(a, n-1)))
        print("S2 average (successful):", f"{sum(s2(a, i) for i in a)/n:.4f}")
    if k == 4:
        print("M4 / M5 recurrences, T(1)=1")
        print(f"{'n':>8}{'4T+n':>15}{'2T+n':>10}{'2T+n lg n':>12}")
        for m in range(4, 21, 4):
            n = 2**m
            print(f"{n:>8}{T(n,4,False):>15}{T(n,2,False):>10}{T(n,2,True):>12}")
            assert T(n,4,False) == 2*n*n - n
            assert T(n,2,False) == n*m + n
            assert T(n,2,True) == n*(1 + m*(m+1)//2)
        print("All closed forms verified.")
    if k == 5:
        n = 1_000_000; L = math.log2(n)
        rows = [("M1 pairwise", n*(n-1)//2), ("M2 rate limiter", m2(n)),
                ("M3 S2 search", math.floor(L)+1), ("M4 current", 2*n*n - n),
                ("M4 redesign", n*L + n), ("M5 analytics", n*(1 + L*(L+1)/2)),
                ("M5 report", 3*n*n + 10*n*L + 50)]
        print(f"Scalability at n = 1,000,000 ({RATE:.0e} ops/s)")
        print(f"{'module':<17}{'operations':>18}{'seconds':>12}  10 min")
        for name, ops in rows:
            t = ops / RATE
            print(f"{name:<17}{ops:>18,.0f}{t:>12,.4g}  {'PASS' if t <= 600 else 'FAIL'}")

for k in ([int(sys.argv[1])] if len(sys.argv) > 1 else range(1, 6)):
    part(k)
