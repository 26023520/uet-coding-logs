num=list(map(int,input().split()))
tang=True
giam=True
for i in range(len(num)-1):
  if a[i]>=a[i+1]:
    tang=False
  if a[i]<=a[i+1]:
    giam = False
if tang:
  print("Tang")
elif giam:
  print("Giam")
else:
  print("Vo danh")