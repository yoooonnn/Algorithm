N = int(input())
m = 1

for i in range(1, N+1):
  m = m * i

a = str(m)
cnt = 0

for i in range(len(a)):
  if a[len(a)-1-i] == '0':
    cnt = cnt + 1
  elif a[len(a)-1-i] != '0':
    break

print(cnt)