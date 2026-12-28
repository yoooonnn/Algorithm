N = input()
cnt = [0 for i in range(26)]
for i in N:
  for j in range(len(cnt)):
    if ord(i) == j+65 or ord(i) == j+97:
      cnt[j] = cnt[j] + 1
candidate = max(cnt)
idx = cnt.index(candidate)
cnt.remove(max(cnt))

if candidate in cnt:
  print('?')
else:
  print(chr(idx+65))