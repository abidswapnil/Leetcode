class Solution:
    def digitSum(self, s: str, k: int) -> str:
      i, a = 0, ''

      if len(s) <= k:
        return s

      while i < len(s):
        b = s[i:i+k]
        a += str(sum(int(x) for x in b))
        i +=k
        if i >= len(s):
          i, s, a = 0, a, ''
          if len(s) <= k: break
          
      return s