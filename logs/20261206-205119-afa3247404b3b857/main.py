def fib(n: int) -> int:
    if n==0:
      return 0
    prev2,prev1=0,1
    for i in range(2,n+1):
      curr=prev1+prev2
      prev2=prev1
      prev1=curr
    return prev1
n = int(input())
print(fib(n))