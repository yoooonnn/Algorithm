N = int(input())
dots = []

for i in range(N):
  a, b = map(int, input().split())
  dots.append([a, b])


min_x = dots[0][0]
max_x = dots[0][0]
min_y = dots[0][1]
max_y = dots[0][1]

for i in range(len(dots)):
  if dots[i][0] < min_x:
    min_x = dots[i][0]
  if dots[i][0] > max_x:
    max_x = dots[i][0]
  if dots[i][1] < min_y:
    min_y = dots[i][1]
  if dots[i][1] > max_y:
    max_y = dots[i][1]

print((max_x-min_x) * (max_y-min_y))