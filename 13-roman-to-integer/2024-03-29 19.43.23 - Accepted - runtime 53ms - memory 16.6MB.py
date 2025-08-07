class Solution:
    def romanToInt(self, s: str) -> int:
      roman = {'I':1, 'V':5, 'X':10, 'L':50, 'C':100, 'D':500, 'M':1000}
      prev = s[len(s)-1]
      
      res = roman[prev]
      
      for i in range(len(s)-2, -1, -1):
        if roman[s[i]] < roman[prev]: res -= roman[s[i]]
        else: res += roman[s[i]]
        prev = s[i]
      
      return res