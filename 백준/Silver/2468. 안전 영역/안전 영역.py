import sys
from collections import deque

input = sys.stdin.readline

dy = [1, -1, 0, 0]
dx = [0, 0, -1, 1]

def bfs(si, sj, k):
    q = deque()
    q.append((si, sj))
    visited[sj][si] = True

    while q:
        x, y = q.popleft()
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]
            if 0 <= nx < N and 0 <= ny < N:
                if rain[ny][nx] > k and not visited[ny][nx]:
                    q.append((nx, ny))
                    visited[ny][nx] = True


N = int(input())
rain = [list(map(int, input().split())) for _ in range(N)]
max_count = 0

for k in range(0, max(map(max, rain)) + 1):
    visited = [[False] * N for _ in range(N)]
    count = 0
    for j in range(N):
        for i in range(N):
            if rain[j][i] > k and not visited[j][i]:
                bfs(i, j, k)
                count += 1
    if count > max_count:
        max_count = count

print(max_count)
