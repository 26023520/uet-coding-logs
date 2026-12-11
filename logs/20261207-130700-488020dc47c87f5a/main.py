arr=list(map(int,input().split()))
k=int(input())
uni_pair={
  (arr[i],arr[j])
  for i in range(len(arr))
  for j in range(i+1,len(arr))
  if arr[i]+arr[j]==k
}
print(sorted(uni_pair,key=lambda x:x[0]))