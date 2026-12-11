a=list(map(int,input().split()))
b=list(map(int,input().split()))
c=[]
check=set(b)
seen=set()
for i in a:
  if i in check and i not in seen:
    seen.add(i)
    c.append(i)
print(c)