import sys
logs = set()
input = sys.stdin.readline
N = int(input())

for _ in range(N):
    name, status = input().split()
    if status == 'enter':
        logs.add(name)
    elif status == 'leave':
        logs.discard(name)

logs = sorted(logs, reverse=True)

print(*logs, sep='\n')