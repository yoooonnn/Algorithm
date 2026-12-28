N, M = map(int, input().split())
m1 = []
m2 = []

for i in range(N):
  a = list(map(int, input().split()))
  m1.append(a)
for i in range(N):
  b = list(map(int, input().split()))
  m2.append(b)
for i in range(N):
  for j in range(M):
    print(m1[i][j]+m2[i][j], end=' ')
  print()
