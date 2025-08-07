class Solution:
    def longestPalindrome(self, s: str) -> str:
      res, l, out = '', 0, None
      if len(s) == 1:
        return s
      
      for i in range(len(s)):
        res += s[i]
        if len(res) > l:
          out = res
          l = len(res)
        for j in range(i+1, len(s)):
          res += s[j]
          if res == res[::-1]:
            if len(res) > l:
              out = res
              l = len(res)
        res = ''
      return out