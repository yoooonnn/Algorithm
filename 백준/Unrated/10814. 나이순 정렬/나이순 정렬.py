import sys

N = int(sys.stdin.readline())
members = []
for i in range(N):
    age, name = sys.stdin.readline().split()
    members.append([i, int(age), name])

members = sorted(members, key=lambda member: (member[1], member[0]))

for i in range(len(members)):
    print(members[i][1], members[i][2])