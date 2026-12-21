import sys
from collections import deque
input = sys.stdin.readline

dx = [0, 0, -1, 1]
dy = [1, -1, 0, 0]

def bfs(x, y):
    dist[y][x] = 0
    q = deque([(x, y)])
    while q:
        x, y = q.popleft()
        for i in range(4):
            nx = x + dx[i]
            ny = y + dy[i]
            if 0 <= nx < m and 0 <= ny < n and graph[ny][nx] and dist[ny][nx] == -1:
                dist[ny][nx] = dist[y][x] + 1
                q.append((nx, ny))



n, m = map(int, input().split())

graph = [list(map(int, input().split())) for _ in range(n)]
dist = [[-1] * m for _ in range(n)]

for i in range(m):
    for j in range(n):
        if graph[j][i] == 2:
            bfs(i, j)
        elif graph[j][i] == 0:
            dist[j][i] = 0


for row in dist:
    print(*row)
