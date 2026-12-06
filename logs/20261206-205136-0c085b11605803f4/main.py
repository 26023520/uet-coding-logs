def uses_only(word,available):
  return set(word.lower()).issubset(set(available.lower()))
def uses_all(word,required_letter):
  return set(required_letter.lower()).issubset(set(word.lower()))
def check_word(word,available,required):
  w=word.lower()
  return len(w)>=4 and required.lower() in w and uses_only(w,available)
def word_score(word,available,required):
  if not check_word(word,available,required):
    return 0
  score =1 if len(word)==4 else len(word)
  return score + (7 if uses_all(word,available) else 0)
available,required,n= input().strip(),input().strip(),int(input())
tong=0
for i in range(n):
  w=input().strip()
  s=word_score(w,available,required)
  tong+=int(s)
  print(w,s)
print("Total:", tong)