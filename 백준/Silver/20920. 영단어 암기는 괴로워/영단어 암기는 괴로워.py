import sys
input = sys.stdin.readline

N, M = map(int, input().split())
counts = dict()

for _ in range(N):
    word = input().strip()
    if len(word) >= M:
        counts[word] = counts.get(word, 0) + 1

words = sorted(counts, key=lambda word: (-counts[word], -len(word), word))

print(*words, sep='\n')