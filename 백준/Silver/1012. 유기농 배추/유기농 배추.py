import sys
sys.setrecursionlimit(10**5)
input = sys.stdin.readline

dx = [1, -1, 0, 0]
dy = [0, 0, 1, -1]

def dfs(y, x):
    visited[y][x] = True
    for i in range(4):
        ny = y + dy[i]
        nx = x + dx[i]
        if farm[ny][nx] and not visited[ny][nx]:
            dfs(ny, nx)

T = int(input())
MAX = 50 + 10

for _ in range(T):
    farm = [[False] *  (MAX) for _ in range(MAX)]
    visited = [[False] *  (MAX) for _ in range(MAX)]  
    M, N, K = map(int, input().split())
      
    for _ in range(K):
        x, y = map(int, input().split())
        farm[y+1][x+1] = True 

    answer = 0
    for i in range(1, N+1):
        for j in range(1, M+1):
            if farm[i][j] and not visited[i][j]:
                dfs(i, j)
                answer += 1    

    print(answer)