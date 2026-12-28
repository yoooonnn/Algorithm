import sys
sys.setrecursionlimit(10**5)
input = sys.stdin.readline

def dfs(idx):
    global graph, visited, answer, order
    visited[idx] = True
    answer[idx] = order
    order += 1

    for j in graph[idx]:
        if not visited[j]:
            dfs(j) 

N, M, R = map(int, input().split())

graph = [[] for _ in range(N+1)]
visited = [False] * (N+1)
answer = [0] * (N+1)
order = 1

for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for i in range(1, N+1):
    graph[i] = sorted(graph[i], reverse=True)

dfs(R)

for i in range(1, N+1):
    print(answer[i])

