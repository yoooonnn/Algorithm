mat = [[0 for i in range(100)] for i in range(100)]

N = int(input())

for i in range(N):
  x, y = map(int, input().split())
  for j in range(x, x+10):
    for k in range(y, y+10):
      mat[j][k] = 1

cnt = 0

for i in range(100):
  for j in range(100):
    if mat[i][j] == 1:
      cnt = cnt + 1

print(cnt)
    