import sys
sys.setrecursionlimit(10**6)
input = sys.stdin.readline
MAX = 1000 + 10

def dfs(x, y):
    global answer
    visited[y][x] = True
    if y == len(graph) - 1:
        answer = "YES"

    for i in range(4):
        nx = x + dx[i]
        ny = y + dy[i] 
        if 0 <= nx < N and 0 <= ny < M and not visited[ny][nx] and not graph[ny][nx]:
            dfs(nx, ny)


dx = [0, 0, -1, 1]
dy = [1, -1, 0, 0]

M, N = map(int, input().split())
graph = [list(map(int, input().strip())) for _ in range(M)]
visited = [[False] * MAX for _ in range(MAX)]
answer = "NO"

for i in range(N):
    if graph[0][i] == 0:
        dfs(i, 0)

print(answer)