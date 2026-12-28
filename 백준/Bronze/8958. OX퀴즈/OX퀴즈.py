T = int(input())

for i in range(T):
  a = input()
  score = 0
  k = 0

  for j in a:
    if j == 'O':
      k = k + 1
    elif j == 'X':
      k = 0
    score = score + k

  print(score)