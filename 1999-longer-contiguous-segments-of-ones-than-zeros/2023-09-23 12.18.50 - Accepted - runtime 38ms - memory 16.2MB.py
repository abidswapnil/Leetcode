class Solution:
  def checkZeroOnes(self, s: str) -> bool:
    ones, zeros, c, prev = 0,0,1,None
    
    if s == '1':
      return True
    
    for char in s:
      if prev and char == prev:
        c += 1
        if char == '1': ones = max(ones, c)
        else: zeros = max(zeros, c)
      else: c = 1
      
      prev = char
    
    return ones > zeros     

s = Solution()
print(s.checkZeroOnes(s = "0"))