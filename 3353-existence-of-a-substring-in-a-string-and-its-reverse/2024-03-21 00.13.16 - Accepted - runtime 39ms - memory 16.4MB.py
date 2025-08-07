class Solution:
    def isSubstringPresent(self, s: str) -> bool:
      res = set()
      
      for i in range(len(s)-1):
        x = s[i]+s[i+1]
        if x == x[::-1] or x in res:
          return True
        res.add(x[::-1])
      
      return False