n = int(input())


def solution(n):
    for i in range(n):
        num = [i]
        for j in str(i):
            num.append(int(j))
        
        if sum(num) == n:
            return i
    
    return 0

print(solution(n))