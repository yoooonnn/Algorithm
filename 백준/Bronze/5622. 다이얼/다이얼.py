S = input()
dial = ['ABC', 'DEF', 'GHI', 'JKL', 'MNO', 'PQRS', 'TUV', 'WXYZ']
t = 0
for i in S:
  t = t + 2
  for j in dial:
    t = t + (dial.index(j)+1) * (i in j)
print(t)
