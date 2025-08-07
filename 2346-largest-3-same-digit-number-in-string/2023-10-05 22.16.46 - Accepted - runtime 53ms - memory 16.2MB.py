class Solution:
    def largestGoodInteger(self, num: str) -> str:
      s, i = -1, 0
      
      while i < len(num):
        a = num[i:i+3]
        if len(set(a)) == 1 and len(a) == 3:
          s = max(int(a), s)
        i += 1
      
      if s == -1: return ''
      
      return str(s)*3 if not s else str(s)