S = input()
c = len(S)
for i in range(len(S)):
  if S[i:i+3] == 'dz=':
    c = c - 2
  elif S[i:i+2] == 'd-':
    c = c - 1
  elif S[i:i+2] == 'lj':
    c = c - 1
  elif S[i:i+2] == 'nj':
    c = c - 1
  elif S[i:i+2] == 'c=':
    c = c - 1
  elif S[i:i+2] == 'c-':
    c = c - 1
  elif S[i:i+2] == 's=':
    c = c - 1
  elif S[i-1] != 'd' and S[i:i+2] == 'z=':
    c = c - 1
print(c)