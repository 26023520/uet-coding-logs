a=list(map(int,input().split()))
b=set(map(int,input().split()))
c=[]
for i in a:
  if i in b and i not in c:
    c.append(i)
print(c)