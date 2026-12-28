import math

def isPrime(n):
  if n == 1:
    return False
  else:
    for i in range(2, int(math.sqrt(n))+1):
      if n % i == 0:
        return False
  return True

N = int(input())
nums = input().split()
pops = []

for i in range(len(nums)):
  if isPrime(int(nums[i])) is False:
    pops.append(i)

print(len(nums) - len(pops))