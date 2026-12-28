s = list(input().split())
asc = True
desc = True

for i in range(len(s)-1):
  if s[i] > s[i+1]:
    asc = False
  elif s[i] < s[i+1]:
    desc = False

if asc==True and desc==False:
  print('ascending')
elif asc == False and desc == True:
  print('descending')
else:
  print('mixed')