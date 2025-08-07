class Solution:
    def removeDigit(self, number: str, digit: str) -> str:
      res = list(number)
      s = float('-inf')
      
      for i in range(len(number)-1, -1, -1):
        if number[i] == digit:
          x = res.pop(i)
          s = max(s, int(''.join(res)))
          res.insert(i, x)
          
      return str(s)  