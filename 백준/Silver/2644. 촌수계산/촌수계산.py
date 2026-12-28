import sys
sys.setrecursionlimit(10 ** 5)
input = sys.stdin.readline

def dfs(a, b):
    global graph, visited, answer
    if a == b: return 
    visited[a] = True
    for i in graph[a]:
        if not visited[i]:
            answer[i] = answer[a] + 1
            dfs(i, b)

n = int(input())
MAX = 100 + 10
graph = [[] for _ in range(n+1)]
visited = [False] * MAX
answer = [0] * MAX

a, b = map(int, input().split())

m = int(input())
for _ in range(m):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

dfs(a, b)

print("-1") if answer[b] == 0 else print(answer[b])