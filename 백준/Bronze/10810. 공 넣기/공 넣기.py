N, M = map(int, input().split())
A = [0 for a in range(N)]
for b in range(M):
  i, j, k = map(int, input().split())
  for c in range(i-1, j):
    A[c] = k
for d in range(N):
  print(A[d], end=' ')