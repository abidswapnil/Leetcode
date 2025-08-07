class Solution:
  def canConstruct(self, ransomNote: str, magazine: str) -> bool:
    rl, ml = list(ransomNote), list(magazine)
    
    for i in range(len(rl)):
      if ransomNote[i] not in ml:
        return False
      else:
        k = ml.index(ransomNote[i])
        rl[i] = 0
        ml[k] = 0
      
    return not sum(rl)
    
    