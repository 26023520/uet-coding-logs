def sum_scores_by_course(records):
  kq={}
  for course,score in records:
    result[course]=result.get(course,0)+score
  return result
n=int(input())
records=[]
for i in range(n):
  course,score=input().split()
  records.append((course,int(score)))
res=sum_scores_by_course(records)
for course,total in res.items():
  print(course,total)