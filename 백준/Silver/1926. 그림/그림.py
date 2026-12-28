def bfs(si, sj):
    global paper, q, visited
    q = [(si, sj)]
    visited[si][sj] = True
    size = 1
    while q:
        ci, cj = q.pop(0)
        for di, dj in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            ni, nj = ci+di, cj+dj
            if (0 <= ni < n) and (0 <= nj < m) and paper[ni][nj] == 1 and not visited[ni][nj]:
                q.append((ni, nj))
                visited[ni][nj] = True
                paper[ni][nj] = 0
                size += 1
    return size

import sys
n, m = map(int, sys.stdin.readline().split())
paper = [list(map(int, sys.stdin.readline().strip().split())) for _ in range(n)]
visited = [[False] * m for _ in range(n)]
count = 0
area = 0

for i in range(n):
    for j in range(m):
        if paper[i][j] == 1:
            count += 1
            temp = bfs(i, j)
            if temp > area:
                area = temp

print(count)
print(area)
