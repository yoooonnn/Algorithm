N = int(input())
a = []

for i in range(N):
  a.append(int(input()))

for i in range(len(a)):
  for j in range(len(a)):
    if a[i] < a[j]:
      temp = a[i]
      a[i] = a[j]
      a[j] = temp
  
for i in range(len(a)):
  print(a[i])