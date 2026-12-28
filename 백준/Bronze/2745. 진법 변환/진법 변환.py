N, B = input().split()

new = [0 for i in range(len(N))]

for i in range(len(N)):
  if 'A' <= N[i] <= 'Z':
     new[i] = ord(N[i]) - ord('A') + 10
  else:
    new[i] = int(N[i])

sum = 0

for i in range(len(new)):
  sum = sum + new[i] * int(B) ** (len(new)-i-1)

print(sum)