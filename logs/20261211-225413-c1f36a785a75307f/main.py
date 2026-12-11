n=int(input())
D={}
for i in range(n):
  key,value=input().split()
  D[key]=int(value)
k=int(input())
R={key:value for key, value in D.items() if value >k}
if not R:
  print("EMPTY")
else:
  for key in sorted(R):
    print(key,R[key])