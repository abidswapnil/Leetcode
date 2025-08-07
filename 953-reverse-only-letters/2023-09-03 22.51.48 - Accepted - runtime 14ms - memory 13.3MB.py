class Solution(object):
  def reverseOnlyLetters(self, s):
    splitted = list(s)
    special_chars = [char for char in splitted if not char.isalpha()]
    
    i,j = 0, len(splitted)-1
    
    while i<=j:
      if splitted[i] not in special_chars and splitted[j] not in special_chars:
        splitted[i], splitted[j] = splitted[j], splitted[i]
        i += 1; j -= 1
      elif splitted[i] in special_chars:
        i+=1
      else:
        j -=1 

    return ''.join(splitted)
    
s = Solution()
print(s.reverseOnlyLetters(s = "a-bC-dEf-ghIj"))
