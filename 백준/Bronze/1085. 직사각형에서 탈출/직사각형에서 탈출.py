x, y, w, h = map(int, input().split())
s = []
s.append(x)
s.append(y)
s.append(w-x)
s.append(h-y)
print(min(s))