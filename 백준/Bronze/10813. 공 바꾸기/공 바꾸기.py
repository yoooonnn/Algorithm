N, M = map(int, input().split())
A = [a+1 for a in range(N)]
for b in range(M):
  i, j = map(int, input().split())
  temp = A[i-1]
  A[i-1] = A[j-1]
  A[j-1] = temp
for c in range(N):
  print(A[c], end=' ')