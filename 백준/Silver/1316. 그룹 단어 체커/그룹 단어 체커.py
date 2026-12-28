N = int(input())
cnt = 0
for i in range(N):
  a = input()
  b = []
  for j in a:
    b.append(a.find(j))
  d = True
  for k in range(len(b)-1):
    if b[k] > b[k+1]:
      d = False
  if d:
    cnt = cnt + 1
print(cnt)