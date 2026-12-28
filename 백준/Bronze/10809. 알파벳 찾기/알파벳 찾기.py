S = input()
B = []
for i in 'abcdefghijklmnopqrstuvwxyz':
  if i not in S:
    B.append(-1)
  else:
    B.append(S.index(i))
for j in B:
  print(j, end=' ')