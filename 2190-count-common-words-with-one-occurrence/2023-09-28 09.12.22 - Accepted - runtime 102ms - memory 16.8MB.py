class Solution:
  def countWords(self, words1: list[str], words2: list[str]) -> int:
    c = 0
    map1 = {}
    for w in words1:
      map1[w] = map1.get(w, 0) + 1
    
    map2 = {}
    for w in words2:
      map2[w] = map2.get(w, 0) + 1
      
    for k in words1:
      if k in words2 and map1[k] == map2[k] == 1:
        c+=1
    return c