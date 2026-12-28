def cal(a, b):
    asum = bsum = 0
    for i in range(M):
        for j in range(M):
            asum += arr[a[i]][a[j]]
            bsum += arr[b[i]][b[j]]
    return abs(asum - bsum)

def dfs(n, a, b):
    global ans
    if n == N:
        if len(a) == len(b):
            ans = min(ans, cal(a, b))
        return

    dfs(n+1, a+[n], b)
    dfs(n+1, a, b+[n])


N = int(input())
arr = [list(map(int, input().split())) for _ in range(N)]

M = N // 2
ans = 100 * M * M
dfs(0, [], [])

print(ans)