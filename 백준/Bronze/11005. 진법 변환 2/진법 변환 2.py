N, B = map(int, input().split())
listA = []

while N != 0:
  listA.append(N%B)
  N = N // B

for i in range(len(listA)):
  if listA[i] > 9:
    listA[i] = chr(listA[i] + 55)
  
for i in range(len(listA)):  
  print(listA[len(listA)-1-i], end='')