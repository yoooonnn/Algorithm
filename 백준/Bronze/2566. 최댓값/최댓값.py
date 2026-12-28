matx = []

for i in range(9):
  r = list(map(int, input().split()))
  matx.append(r)

M = matx[0][0] 
x = 0
y = 0

for i in range(9):
  for j in range(9):
    if matx[i][j] >= M:
      M = matx[i][j]
      x = i
      y = j

print(M)
print(x+1, y+1)