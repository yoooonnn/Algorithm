import sys
from collections import deque

dy = [1, -1, 0, 0]
dx = [0, 0, -1, 1]

def bfs(paint, si, sj):
    q = deque()
    q.append((si, sj))
    visited[sj][si] = True

    while q:
        x, y = q.popleft()
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]
            if 0 <= nx < n and 0 <= ny < n:
                if paint[ny][nx] == paint[y][x] and not visited[ny][nx]:
                    q.append((nx, ny))
                    visited[ny][nx] = True

input = sys.stdin.readline
n = int(input())
paint = [list(input().strip()) for _ in range(n)]
visited = [[False] * n for _ in range(n)]
cnt = 0
cnt_ = 0
for k in ['R', 'G', 'B']:
    for j in range(n):
        for i in range(n):
            if paint[j][i] == k and not visited[j][i]:
                bfs(paint, i, j)
                cnt += 1
blind_paint = []
for row in paint:
    blind_paint.append(['R' if c == 'G' else c for c in row])

visited = [[False] * n for _ in range(n)]
for k in ['R', 'B']:
    for j in range(n):
        for i in range(n):
            if blind_paint[j][i] == k and not visited[j][i]:
                bfs(blind_paint, i, j)
                cnt_ += 1

print(cnt)
print(cnt_)