A = []
for i in range(10):
  A.append(int(input()))
B = []
for j in range(10):
  if (A[j]%42) not in B:
    B.append(A[j]%42)
print(len(B))