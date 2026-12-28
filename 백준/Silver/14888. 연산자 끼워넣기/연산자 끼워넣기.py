def dfs(n, s, add, sub, mul, div):
    global M, m

    if s < int(-1e9) or s > int(1e9):
        return -1

    if n == N:
        m = min(m, s)
        M = max(M, s)

    if add > 0:
        dfs(n+1, s+A[n], add-1, sub, mul, div)

    if sub > 0:
        dfs(n + 1, s-A[n], add, sub-1, mul, div)

    if mul > 0:
        dfs(n+1, s*A[n], add, sub, mul-1, div)

    if div > 0:
        dfs(n+1, int(s/A[n]), add, sub, mul, div-1)

N = int(input())
A = list(map(int, input().split()))
add, sub, mul, div = map(int, input().split())

m, M = int(1e9), int(-1e9)

dfs(1, A[0], add, sub, mul, div)

print(M)
print(m)