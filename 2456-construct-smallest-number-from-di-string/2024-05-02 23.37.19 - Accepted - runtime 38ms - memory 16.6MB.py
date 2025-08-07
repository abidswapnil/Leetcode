class Solution:
    def smallestNumber(self, pattern: str) -> str:
      i, ans, d = 0, '', ''
  
      while i < len(pattern):
        while i < len(pattern) and pattern[i] == 'D':
          i += 1
          d += str(i)
        while i < len(pattern) and pattern[i] == 'I':
          i += 1
          ans += str(i)
          if d:
            ans += d[::-1]
            d = ''
      ans += str(i+1)
      if d: ans += d[::-1]
      return ans
            