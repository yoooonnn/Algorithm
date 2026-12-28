while True:
  a = input()
  l = len(a)
  if a == '0':
    break
  p = 1
  for i in range(l//2):
    if a[i] != a[-1*(i+1)]:
      p = 0
  if p:
    print('yes')
  else:
    print('no')