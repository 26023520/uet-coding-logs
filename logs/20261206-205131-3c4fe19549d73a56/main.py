def is_isomorphic(a: str, b: str) -> bool:
   if len(a)!=len(b):
      return False
   map_a_to_b={}
   map_b_to_a={}
   for char_a,char_b in zip(a,b):
     if char_a in map_a_to_b:   
       if map_a_to_b[char_a]!=char_b:
         return False
     else:
       map_a_to_b[char_a]=char_b
     if char_b in map_b_to_a:
       if map_b_to_a[char_b]!=char_a:
         return False
     else:
       map_b_to_a[char_b]=char_a
   return True

a, b = input().split()
print(is_isomorphic(a, b))