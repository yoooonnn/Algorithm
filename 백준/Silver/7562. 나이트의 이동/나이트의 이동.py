import sys
from collections import deque
input = sys.stdin.readline

dy = [2, 1, -1, -2, -2, -1, 1, 2]
dx = [1, 2, 2, 1, -1, -2, -2, -1]

def bfs(si, sj, ei, ej):

    # 시작과 끝이 같으면 0
    if si == ei and sj == ej:
        return 0

    q = deque()
    q.append((si, sj))
    grid[sj][si] = 1

    while q:
        x, y = q.popleft()

        if x == ei and y == ej:
            return grid[y][x] - 1

        for i in range(8):
            nx = x + dx[i]
            ny = y + dy[i]

            if 0 <= nx < L and 0 <= ny < L:
                if grid[ny][nx] == 0:
                    grid[ny][nx] = grid[y][x] + 1
                    q.append((nx, ny))

T = int(input())
for _ in range(T):
    L = int(input())
    grid = [[0] * (L) for _ in range(L)]
    ci, cj = map(int, input().split())
    ei, ej = map(int, input().split())
    print(bfs(ci, cj, ei, ej))

