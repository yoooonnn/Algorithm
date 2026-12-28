while True:
  
  N = int(input())

  l = []
  
  if N == -1:
    break
    
  for i in range(1, N):
    if N % i == 0 :
      l.append(i)

  if sum(l) != N:
    print(f'{N} is NOT perfect.')

  else:
    print(f'{N} = ', end='')
    for i in range(len(l)-1):
      print(f'{l[i]} + ', end='')
    print(f'{l[len(l)-1]}')
    
    