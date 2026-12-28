import sys
input = sys.stdin.readline

N = int(input())
turn = None

def take_turn(turn):
    if turn is None or turn == "CY":
        next = "SK"
    elif turn == "SK":
        next = "CY"
    else:
        return None
    return next

while N > 0:
    turn = take_turn(turn)
    if N >= 3:
        N -= 3
    else:
        N = N - 1

print(turn)
