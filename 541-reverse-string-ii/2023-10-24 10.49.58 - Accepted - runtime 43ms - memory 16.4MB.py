class Solution:
    def reverseStr(self, s: str, k: int) -> str:
      i, res = 0, ''
      
      while i < len(s):
        temp = i
        u = s[i:i+k][::-1]
        res += u
        i += 2 * k
        v = s[temp+k:i]
        res += v
        
      return res