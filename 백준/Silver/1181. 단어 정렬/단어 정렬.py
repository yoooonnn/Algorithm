import sys

N = int(sys.stdin.readline())
words_set = set()

for _ in range(N):
    words_set.add(sys.stdin.readline().strip())

words = sorted(words_set, key=lambda word: (len(word), word))

print(*words, sep='\n')
