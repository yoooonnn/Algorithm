T = int(input())
for i in range(T):
  C = int(input())
  a = C // 25
  C = C % 25
  b = C // 10
  C = C % 10
  c = C // 5
  d = C % 5
  print(a, b, c, d)
  