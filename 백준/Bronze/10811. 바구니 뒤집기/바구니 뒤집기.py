N, M = map(int, input().split())
A = [a+1 for a in range(N)]
for b in range(M):
  B = []
  i, j = map(int, input().split())
  for c in range(i-1, j):
    B.append(A[c])
  for d in range(len(B)):
    A[j-1-d] = B[d]
for e in range(N):
  print(A[e], end=' ')