d1=eval(input())
d2=eval(input())
res={k:d1.get(k,0)+d2.get(k,0) for k in sorted(set(d1).union(d2))}
print(res)