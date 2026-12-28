import sys
input = sys.stdin.readline

a, b = input().split()

a = int(a[::-1])
b = int(b[::-1])
sum = a + b
sum = (str(sum))[::-1]

print(int(sum))