import sys
N = int(sys.stdin.readline())
A = set()

for _ in range(N):
    A.add(int(sys.stdin.readline()))

for i in sorted(A):
    print(i)