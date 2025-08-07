class Solution:
  def canBeTypedWords(self, text: str, brokenLetters: str) -> int:
    def checker(a,b):
      for char in a:
        if char in b:
          return False
      return True
    
    textS = text.split()
    
    i,c = 0,0
    while i < len(textS):
      if checker(textS[i], brokenLetters):
        c +=1
      i += 1
    
    return c
      
    
s = Solution()
print(s.canBeTypedWords(text = "lat cod", brokenLetters = "e"))