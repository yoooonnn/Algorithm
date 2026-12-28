import sys
sys.setrecursionlimit(10**5)
input = sys.stdin.readline

def dfs(idx):
    global graph, visited, answer, cnt
    visited[idx] = 1
    answer[idx] = cnt
    cnt += 1

    for i in graph[idx]:
        if not visited[i]:
            dfs(i)

N, M, R = map(int, input().split())
MAX = 100000 + 10

graph = [[] for _ in range(N+1)]
visited = [0] * MAX
answer = [0] * MAX
cnt = 1

for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u) 

for i in range(1, N+1):
    graph[i] = sorted(graph[i])

dfs(R)

for i in range(1, N+1):
    print(answer[i])
