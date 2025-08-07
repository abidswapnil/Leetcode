class Solution:
    def longestPalindrome(self, s: str) -> str:
      res, l, out = '', 0, None
      
      for i in range(len(s)):
        res += s[i]
        for j in range(i+1, len(s)):
          res += s[j]
          if res == res[::-1]:
            if len(res) > l:
              out = res
              l = len(res)
        res = ''
      return s[0] if out is None else out