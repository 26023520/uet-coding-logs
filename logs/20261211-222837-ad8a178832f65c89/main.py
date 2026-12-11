items=input().split()
k=int(input())
d={}
for i in range(0,len(items),2):
  key=items[i]
  value=int(items[i+1])
  d[key]=value
new_d={key: value for key, value in d.items() if avlue>k}
print(new_d)
