while True:
  A, B, C = map(int, input().split())
  if A==0 and B==0 and C==0:
    break
  elif A+B<=C or B+C<=A or C+A<=B:
    print('Invalid')
  elif A==B and B==C:
    print('Equilateral')
  elif A==B or B==C or C==A:
    print('Isosceles')
  else:
    print('Scalene')