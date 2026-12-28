# 블랙잭
import itertools

N, M = map(int, input().split())
cards = sorted(list(map(int, input().split())))
cards = list(map(sum, list(itertools.combinations(cards, 3))))

if cards[0] <= M:
    blackjack = cards[0]

for i in cards:
    if i <= M and blackjack < i:
        blackjack = i

print(blackjack)