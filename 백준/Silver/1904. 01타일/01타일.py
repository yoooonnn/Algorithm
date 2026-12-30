import sys
input = sys.stdin.readline
MOD = 15746

N = int(input())
pprev = 1
prev = 2

if N == 1:
    print(pprev)
elif N == 2:
    print(prev)
else:
    for i in range(3, N+1):
        new = (pprev + prev) % MOD
        pprev = prev
        prev = new

    print(prev)