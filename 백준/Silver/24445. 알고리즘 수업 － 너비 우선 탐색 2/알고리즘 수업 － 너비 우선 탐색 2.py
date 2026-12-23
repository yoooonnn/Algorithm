import sys
from collections import deque
input = sys.stdin.readline

def bfs(start):
    q = deque([start])
    visited[start] = count = 1

    while q:
        cur = q.popleft()
        for next in graph[cur]:
            if not visited[next]:
                count += 1
                q.append(next)
                visited[next] = count


N, M, R = map(int, input().split())

graph = [[] for _ in range(N+1)] 
visited = [0] * (N+1)

for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for i in graph:
    i.sort(reverse=True)

bfs(R)

print(*visited[1:], sep='\n')