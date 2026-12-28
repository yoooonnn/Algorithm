def dfs(n, profit):
    global ans

    if n >= N:
        ans = max(ans, profit)
        return 
    
    if n + T[n] <= N:
        dfs(n + T[n], profit + P[n])

    dfs(n + 1, profit)




N = int(input())

T = [0] * N
P = [0] * N

for i in range(N):
    t, p = map(int, input().split())
    T[i], P[i] = t, p


ans = 0
v = [0] * (N)
dfs(0, 0)

print(ans)