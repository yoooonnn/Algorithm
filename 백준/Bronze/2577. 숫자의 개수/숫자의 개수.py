A = int(input())
B = int(input())
C = int(input())

m = A * B * C
n = [0 for i in range(10)]

for i in str(m):
  for j in range(10):
    if i == str(j):
      n[j] = n[j] + 1

for i in n:
  print(i)