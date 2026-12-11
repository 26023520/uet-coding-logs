list=input().split()
counts={}
for i in list:
  counts[i]=counts.get(i,0)+1
print(counts)