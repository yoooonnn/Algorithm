import sys
input = sys.stdin.readline

# dfs 
def dfs(idx):
    global graph, visited
    visited[idx] = True
    for i in range(1, N+1):
        if graph[idx][i] and not visited[i]:
            dfs(i)


# N: 정점의 개수
# M: 간선의 개수
N, M = map(int, input().split())

# Graph
graph = [[False] * (N+1) for _ in range(N+1)]
visited = [False] * (N+1)
answer = 0

# u-v 간선 연결
for _ in range(M):
    u, v = map(int, input().split())
    graph[u][v], graph[v][u] = True, True

for i in range(1, N+1):
    if not visited[i]:
        dfs(i)
        answer += 1

print(answer)