num=list(map(int,input().split()))
tong=0
kq=[]
for i in num:
  tong+=i
  kq.append(tong)
print(kq)