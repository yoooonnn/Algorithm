import sys
sys.setrecursionlimit(10**6)
input = sys.stdin.readline

def dfs(x, y):
    visited[y][x] = True
    for i in range(8):
        nx = x + dx[i]
        ny = y + dy[i] 
        if 0 <= nx < w and 0 <= ny < h and island[ny][nx] and not visited[ny][nx]:
            dfs(nx, ny)

dx = [0, 1, 1, 1, 0, -1, -1, -1]
dy = [1, 1, 0, -1, -1, -1, 0, 1]

while True:
    w, h = map(int, input().split())
    if w == 0 and h == 0:
        break
    island = [list(map(int, input().split())) for _ in range(h)]
    visited = [[False] * w for _ in range(h)]
    answer = 0

    for j in range(h):
        for i in range(w):
            if island[j][i] and not visited[j][i]:
                answer += 1
                dfs(i, j)

    print(answer)