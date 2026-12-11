num=list(map(int,input().split()))
res=[]
for x in num: 
  if x not in res:
      res.append(x)
print(res)
