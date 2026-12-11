from collections import deque
tuple=tuple(map(int,input().split()))
k=int(input())
d=deque(t)
d.rotate(-k)
print(d)