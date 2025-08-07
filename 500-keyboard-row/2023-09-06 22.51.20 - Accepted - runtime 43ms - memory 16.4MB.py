from typing import List


class Solution:
  def checker(self, string1, string2):
    for char in string1:
      if char not in string2:
        return False
    return True
  
  def findWords(self, words: List[str]) -> List[str]:
    keyboard = ['qwertyuiop', 'asdfghjkl', 'zxcvbnm']
    words = [word for word in words]
    
    return [word for word in words if s.checker(word.lower(), keyboard[0]) or s.checker(word.lower(), keyboard[1]) or s.checker(word.lower(), keyboard[2])]
      

s = Solution()
print(s.findWords(words = ["Hello","Alaska","Dad","Peace"]))