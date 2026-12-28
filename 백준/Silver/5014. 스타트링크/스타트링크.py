def bfs(s, g):
    q = []
    v = [0] * (F+1)

    q.append(s)
    v[s] = 1

    while q:
        c = q.pop(0)
        if c == g:
            return v[g] - 1

        for i in (c + U, c - D):
            if 1<=i<=F and v[i] == 0:
                q.append(i)
                v[i] = v[c] + 1
        
    return "use the stairs"

F, S, G, U, D = map(int, input().split())
print(bfs(S, G))


