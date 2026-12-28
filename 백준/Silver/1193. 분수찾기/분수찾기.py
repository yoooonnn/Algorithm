N = int(input())
cnt = 1
sum = 1

while sum < N:
  cnt = cnt + 1
  sum = sum + cnt

if cnt % 2 != 0 :
  print(f'{cnt + 1 -(N - (sum - cnt))}/{N - (sum - cnt)}')

else:
  print(f'{N - (sum - cnt)}/{cnt + 1 -(N - (sum - cnt))}')