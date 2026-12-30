import sys
input = sys.stdin.readline
line = input().strip()

stack = []
pieces = 0

for idx, ch in enumerate(line):
    if ch == '(':
        stack.append(ch)
    elif stack and ch == ')':
        stack.pop()
        if idx > 0 and line[idx-1] == '(':
            pieces += len(stack)
        else:
            pieces += 1

print(pieces)