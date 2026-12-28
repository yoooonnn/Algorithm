import sys

n = int(sys.stdin.readline())

rate = []
cut = []

for i in range(n):
  rate.append(int(sys.stdin.readline()))

rate.sort()

if len(rate) == 0:
  print(0)

else:
  a = int(n * 0.15 + 0.5)
  cut = rate[a:n-a]
  print(int(sum(cut)/len(cut)+0.5))


  