def cucdai(arr):
  if len(arr)<3:
    return 0
  tong=0
  for i in range(1,len(arr)-1):
    if arr[i]>arr[i-1] and arr[i] > arr[i+1]:
      tong+=arr[i]
  return tong
num=list(map(int,input().split()))
print(cucdai(num))
      