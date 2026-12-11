num=list(map(int,input().split()))
result={
  'positives':0,
  'negatives':0,
  'zeros':0
}
for i in num:
  if num>0:
    positives+=1
  elif num<0:
    negatives+=1
  else:
    zeros+=1
print(result)