n = int(input())
sizes = list(map(int, input().split()))
t, p = map(int, input().split())
cnt = 0
for i in sizes:
    cnt += i // t
    if i % t != 0:
        cnt += 1
pens = n // p
pen = n % p

print(cnt)
print(pens, end = ' ')
print(pen)