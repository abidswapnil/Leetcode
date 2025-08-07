class Solution:
  def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
    word1_map = {}
    word2_map = {}
    
    for i in word1:
      word1_map[i] = word1_map.get(i, 0) + 1
    
    for j in word2:
      word2_map[j] = word2_map.get(j, 0) + 1
      
    for x in word1+word2:
      if x in word1_map and x in word2_map:
        d = abs(word1_map[x] - word2_map[x])
      else: d = word1_map[x] if x in word1_map else word2_map[x]
      if d > 3:
        return False
    return True
