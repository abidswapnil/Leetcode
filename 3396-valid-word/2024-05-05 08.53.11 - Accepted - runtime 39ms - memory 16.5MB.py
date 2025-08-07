class Solution:
  def isValid(self, word: str) -> bool:
    map = {'s':False, 't':False, 'f':False, 'sp': True}
    
    for char in word:
      if char.islower() or char.isupper() or char.isdigit():
        map['s'] = True
      elif char in '@$#':
        map['sp'] = False
      if char.isalpha():
        if char in 'aeiouAEIOU':
          map['t'] = True
        else:
          map['f'] = True
          
    
    if len(word) >= 3 and all(x for x in map.values()):
      return True
    return False