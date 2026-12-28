N = int(input())                        
A = list(map(int, input().split()))     
B, C = map(int, input().split())        

ans = N

for a in A:
    if a > B:
        if (a - B) % C == 0:
            ans = ans + ((a - B) // C)
        else:
            ans = ans + ((a - B) // C + 1) 
print(ans)