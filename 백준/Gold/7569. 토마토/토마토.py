from collections import deque

def bfs():
    q = deque()
    v = [[[0] * M for _ in range(N)] for _ in range(H)]

    cnt = 0
    
    for i in range(H):
        for j in range(N):
            for k in range(M):
                if arr[i][j][k] == 1:   # 익은 토마토
                    q.append((i, j, k))
                    v[i][j][k] = 1
                elif arr[i][j][k] == 0: # 안 익은 토마토 
                    cnt += 1
    
    while q:
        ci, cj, ck = q.popleft()

        # 6방향, 범위내, 미방문, arr[] == 0
        
        for di, dj, dk in ((0, -1, 0), (0, 1, 0), (0, 0, -1), (0, 0, 1), (-1, 0, 0), (1, 0, 0)):
            ni, nj, nk = ci+di, cj+dj, ck+dk

            if 0<=ni<H and 0<=nj<N and 0<=nk<M and v[ni][nj][nk] == 0 and arr[ni][nj][nk] == 0:
                q.append((ni, nj, nk))
                v[ni][nj][nk] = v[ci][cj][ck] + 1
                cnt -= 1

    if cnt == 0: return v[ci][cj][ck] - 1
    else: return - 1
                      

M, N, H = map(int, input().split())
arr = [[list(map(int, input().split())) for _ in range(N)] for _ in range(H)]
ans = bfs()
print(ans)
