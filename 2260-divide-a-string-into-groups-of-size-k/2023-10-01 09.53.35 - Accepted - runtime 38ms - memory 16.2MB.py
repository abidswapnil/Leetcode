class Solution:
    def divideString(self, s: str, k: int, fill: str) -> List[str]:
      res,i = [], 0
    
      while i < len(s):
        l = len(s[i:i+k])
        if l < k:
          res.append(s[i:i+k] + fill* (k-l))
        else:res.append(s[i:i+k])
        i +=k
        
      return res  