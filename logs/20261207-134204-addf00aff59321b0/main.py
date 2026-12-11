num=list(map(int,input().split()))
res=[]
for x in num: 
  if x not in num:
      res.append(x)
print(res)
