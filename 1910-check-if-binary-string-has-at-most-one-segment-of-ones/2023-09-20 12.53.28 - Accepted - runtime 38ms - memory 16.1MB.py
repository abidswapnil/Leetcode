class Solution:
  def checkOnesSegment(self, s: str) -> bool:
    c = 0
    prev = None
    
    if s == '1':
      return True
    
    for char in s:
      if char == '1':
        if char == prev:
         pass
        else: c +=1
      prev = char
      
       
    return c == 1

s = Solution()
print(s.checkOnesSegment(s = "10011"))