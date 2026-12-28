import sys
sys.setrecursionlimit(10**6)
MAX = 100000 + 10
input = sys.stdin.readline

def dfs(idx):
    visited[idx] = True
    for i in graph[idx]:
        if not visited[i]:
            dfs(i)
            answer[i] = idx


N = int(input())

graph = [[] for _ in range(N+1)]
visited = [False] * MAX
answer = [0] * MAX

for _ in range(N-1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

dfs(1)

for i in range(2, N+1):
    print(answer[i])
