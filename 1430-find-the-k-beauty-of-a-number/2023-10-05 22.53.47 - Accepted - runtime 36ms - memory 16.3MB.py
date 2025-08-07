class Solution:
    def divisorSubstrings(self, num: int, k: int) -> int:
      c, i, _num = 0, 0, str(num)
      
      while i <= len(_num)-k:
        try:
          if not num % int(_num[i:i+k]): c +=1
          i += 1
        except(ZeroDivisionError):
          i +=1
      
      return c  