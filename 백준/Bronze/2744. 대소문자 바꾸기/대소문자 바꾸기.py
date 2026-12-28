import sys

word = sys.stdin.readline().strip()

for c in word:
    if c.isupper():
        print(c.lower(), end='')
    else:
        print(c.upper(), end='')