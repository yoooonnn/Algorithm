N, X = map(int, input().split())
g = list(map(int, input().split()))
for i in range(N):
  if g[i] < X:
    print(g[i], end=' ')