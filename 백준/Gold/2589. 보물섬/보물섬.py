import sys
from collections import deque

input = sys.stdin.readline

dy = [1, -1, 0, 0]
dx = [0, 0, -1, 1]

def bfs(si, sj):
    q = deque()
    q.append((si, sj))
    visited = [[-1] * M for _ in range(N)]
    visited[sj][si] = 0

    max_dist = 0

    while q:
        x, y = q.popleft()

        if visited[y][x] > max_dist:
            max_dist = visited[y][x]

        for k in range(4):
            nx = x + dx[k]
            ny = y + dy[k]
            if 0 <= nx < M and 0 <= ny < N:
                if grid[ny][nx] == 'L' and visited[ny][nx] == -1:
                    visited[ny][nx] = visited[y][x] + 1
                    q.append((nx, ny))

    return max_dist


# N: 세로의 크기 / M: 가로의 크기
N, M = map(int, input().split())
grid = [input().strip() for _ in range(N)]
result = 0

for j in range(N):
    for i in range(M):
        if grid[j][i] == 'L':
            dist = bfs(i, j)
            if result < dist:
                result = dist

print(result)