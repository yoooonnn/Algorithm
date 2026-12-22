from collections import deque
import sys
input = sys.stdin.readline

def bfs(idx):
    q = deque([idx])
    order = 1
    visited[idx] = order

    while q:
        cur = q.popleft()
        for nxt in graph[cur]:
            if not visited[nxt]:
                order += 1
                visited[nxt] = order
                q.append(nxt)
         

N, M, R = map(int, input().split())

graph = [[] for _ in range(N+1)]
visited = [0] * (N+1)

for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

for neighbors in graph:
    neighbors.sort()

bfs(R)

print(*visited[1:], sep="\n")