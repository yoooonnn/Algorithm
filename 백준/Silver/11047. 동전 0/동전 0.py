import sys
input = sys.stdin.readline

N, K = map(int, input().split())
values = [int(input()) for _ in range(N)]
count = 0

for value in reversed(values):
    if K >= value:
        count += K // value        
        K = K % value

print(count)