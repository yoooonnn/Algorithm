import sys
import heapq
input = sys.stdin.readline

max_heap = list()
heapq.heapify(max_heap)
N = int(input())
for _ in range(N):
    x = int(input())
    if x == 0:
        if max_heap:
            print((-1) * heapq.heappop(max_heap))
        else:
            print(0)
    else:
        heapq.heappush(max_heap, -x)