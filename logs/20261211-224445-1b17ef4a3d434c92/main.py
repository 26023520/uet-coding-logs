def sum_scores_by_course(records):
  kq={}
  for course,score in records:
    result[course]=result.get(course,0)+score
  return result
