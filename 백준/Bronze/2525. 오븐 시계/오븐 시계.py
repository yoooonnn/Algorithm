h, m = map(int, input().split())
o = int(input())

h = h + o//60
m = m + o%60

if h >= 24:
  if m >= 60:
    h = h + 1
    m = m - 60
  h = h - 24
else:
  if m >= 60:
    h = h + 1
    m = m - 60
    if h >= 24:
      h = h - 24
print(h, m)