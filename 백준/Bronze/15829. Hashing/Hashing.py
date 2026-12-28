# Hashing

L = int(input())
s = input()
hashing = 0

for i in range(L):
    hashing += (ord(s[i]) - 96) * (31 ** i)

print(hashing % 1234567891)