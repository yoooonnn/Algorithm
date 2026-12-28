import sys
K = int(sys.stdin.readline())
a = []
for _ in range(K):
    n = int(sys.stdin.readline())
    if n == 0:
        a.pop()
    else:
        a.append(n)
print(sum(a))