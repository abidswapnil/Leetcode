class Solution:
  def countWords(self, words1: List[str], words2: List[str]) -> int:
    c = 0
    for w in words1:
      if w in words2 and words1.count(w) == words2.count(w) == 1:
        c +=1
        
    return c