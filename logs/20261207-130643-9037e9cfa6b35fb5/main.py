line=input().split()
result={}
for i in line:
  key,value=i.split(':',1)
  if key not in result:
    result[key]=[]
  result[key].append(value)
print(result)