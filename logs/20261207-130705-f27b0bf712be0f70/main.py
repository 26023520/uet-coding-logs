num=list(map(int,input().split()))
freq={}
for x in num:
  freq[x]=freq.get(x,0)+1
max=0
ans=None
for num,count in freq.items():
  if count>max or (count==max and num<ans):
    max=count
    ans=num
print(ans)