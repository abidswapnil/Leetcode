class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
      c, l = s.count('1'), len(s)
      rev = sorted(s, reverse=True)
      
      if c == 1:
        return ''.join(sorted(s))
      
      for i in range(len(s)-1):
        if rev[i] == '1' and rev[i+1] == '0':
          rev[l-1], rev[i] = rev[i], rev[l-1]
      
      return ''.join(rev)