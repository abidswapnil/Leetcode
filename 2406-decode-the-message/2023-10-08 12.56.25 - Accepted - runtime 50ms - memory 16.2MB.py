class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
      stack, res = [], []
  
      for l in key:
        if l != ' ' and l not in stack:
          stack.append(l)
      
      for a in message:
        if a != ' ':
          id = stack.index(a)
          res.append(chr(97+id))
        else:
          res.append(a)
      
      return ''.join(res)
        