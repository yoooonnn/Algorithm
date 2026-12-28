a, n = map(int, input().split())
s = []

for i in range(1, a+1):
  if a % i == 0:
    s.append(i)

if n > len(s):
  print(0)

else:
  print(s[n-1])