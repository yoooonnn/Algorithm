import sys
input = sys.stdin.readline

while True:
    length = list(map(int, input().split()))
    if sum(length) == 0: 
        break
    length = sorted(length)
    
    if (length[-1] ** 2 == (length[0] ** 2 + length[1] ** 2)):
        print('right')
    else:
        print('wrong')
    