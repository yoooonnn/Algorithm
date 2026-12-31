import sys
input = sys.stdin.readline

K, N = map(int, input().split())
lengths = [int(input()) for _ in range(K)]

start = 1   
end = max(lengths)
while start <= end:
    mid = (start + end) // 2
    count = 0
    for length in lengths:
        count += length // mid
    if count < N:
        end = mid - 1
    else:
        start = mid + 1
        max_length = mid

print(max_length)