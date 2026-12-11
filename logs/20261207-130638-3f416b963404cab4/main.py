from collections import deque
t=tuple(map(int,input().split()))
k=int(input())
d=deque(t)
d.rotate(-k)
print(tuple(d))