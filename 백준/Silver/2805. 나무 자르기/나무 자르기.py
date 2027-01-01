import sys
input = sys.stdin.readline
N, M = map(int, input().split())
heights = list(map(int, input().split()))

start = 0
end = max(heights)
max_length = -1

while start <= end:
    mid = (start + end) // 2
    get = 0
    for height in heights:
        if height > mid:
            get += (height - mid)
    if get < M:
        end = mid - 1
    else:
        max_length = mid
        start = mid + 1

print(max_length)