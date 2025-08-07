class Solution:
  def reformatNumber(self, number: str) -> str:
    new = ''.join(x for x in number if x.isdigit())
    l = len(new)
    trial = ''
    final, i = '', 0
    
    while i < len(new):
      toAdd = l - i
      if toAdd > 4:
        while len(trial) < 3:
          trial += new[i]
          i +=1
        final += trial + '-'
        trial = ''
      elif toAdd <= 3:
        final += new[i]
        i +=1
      elif toAdd == 4:
        while len(trial) < 2:
          trial += new[i]
          i +=1
        final += trial + '-'
        trial = ''
        
        
    return final
    

s = Solution()
print(s.reformatNumber(number = "123 4-5678"))
#new = '123456'