from collections import deque
tuple=tuple(map(int,input().split()))
k=int(input())
d=deque(tuple)
d.rotate(-k)
print(tuple())