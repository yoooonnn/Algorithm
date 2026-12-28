import math

def isPrime(n):
  if n == 1:
    return False
  else:
    for i in range(2, int(math.sqrt(n))+1):
      if n % i == 0:
        return False
  return True

M = int(input())
N = int(input())
new = []

for i in range(M, N+1):
  if isPrime(i) is True:
    new.append(i)

if len(new):
  print(sum(new))
  print(new[0])
else:
  print(-1)