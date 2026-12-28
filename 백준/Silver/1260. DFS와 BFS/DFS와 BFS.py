def dfs(idx):
    global visited_dfs
    visited_dfs[idx] = True
    print(idx, end = ' ')
    for next in range(1, N+1):
        if not visited_dfs[next] and L[next][idx]:
            dfs(next)

def bfs(start):
    global visited_bfs, q
    q = [start]
    visited_bfs[start] = True
    while q:
        cur = q.pop(0)
        print(cur, end=' ')
        for next in range(1, N+1):
            if not visited_bfs[next] and L[cur][next]:
                q.append(next)
                visited_bfs[next] = True

import sys
N, M, V = map(int, sys.stdin.readline().split())
L = [[False] * (N+1) for _ in range(N+1)]

# Link
for _ in range(M):
    a, b = map(int, sys.stdin.readline().split())
    L[a][b] = L[b][a] = True

# Visited
visited_dfs = [False] * (N+1)
visited_bfs = [False] * (N+1)

# 1. DFS
dfs(V)
print()

# 2. BFS
bfs(V)
