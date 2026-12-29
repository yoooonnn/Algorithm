def solution(dirs):
    cx, cy = 0, 0
    answer = set()
    for dir in dirs:
        dx, dy = move(dir)
        nx, ny = cx + dx, cy + dy
        if (-5 <= nx <= 5) and (-5 <= ny <= 5):
            answer.add((cx, cy, nx, ny))
            answer.add((nx, ny, cx, cy))
            cx, cy = nx, ny
    return len(answer) / 2

def move(dir):
    if dir == "U":
        dx, dy = 0, 1
    elif dir == "D":
        dx, dy = 0, -1
    elif dir == "L":
        dx, dy = -1, 0
    elif dir == "R":
        dx, dy = 1, 0
    return dx, dy