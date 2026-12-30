import sys
import heapq
input = sys.stdin.readline

N = int(input())
cards = [int(input()) for _ in range(N)]
heapq.heapify(cards)
count = 0

while len(cards) > 1:
    x = heapq.heappop(cards)
    y = heapq.heappop(cards)
    count += x + y
    heapq.heappush(cards, x+y)

print(count)