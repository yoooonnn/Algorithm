def dfs(k, dungeons, visited):
    best = 0
    for i in range(len(dungeons)):
        need, cost = dungeons[i]
        if not visited[i] and k >= need:
            visited[i] = True
            best = max(best, 1 + dfs(k - cost, dungeons, visited))
            visited[i] = False
    return best

def solution(k, dungeons):
    visited = [False] * len(dungeons)
    return dfs(k, dungeons, visited)