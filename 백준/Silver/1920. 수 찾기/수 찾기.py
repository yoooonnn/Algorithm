
import sys

N = int(sys.stdin.readline())
a = list(map(int, sys.stdin.readline().split()))
a.sort()

M = int(sys.stdin.readline())
b = list(map(int, sys.stdin.readline().split()))

for i in range(M):
  l, r = 0, N-1
  exist = 0
  while l <= r:
    mid = (l + r) // 2
    if b[i] == a[mid]:
      exist = 1
      break
    elif b[i] > a[mid]:
      l = mid + 1
    elif b[i] < a[mid]:
      r = mid - 1
  if exist:
    print(1)
  else:
    print(0)


      
    
    